#!/usr/bin/env python3
"""spec-distill — 컨텍스트 쌓기 상태 파일(`<줄기>-context.state.md` 와 옛 꼴 이름)의 진입 판정 · 옛 자리 이월 · 끝났다는 표시.

CLI (판결은 stdout 마지막 줄):
  interview_state.py entry --arg <경로|""> --session <sid> [--cwd <dir>]
    rc: 0 · 2 `context-state: REJECT …`(옛 seed 로 부른 것 포함)
    `RESUME` 앞 줄: 결과 문서가 있으면 `brief: <절대경로>`, 상태 파일의 세션 번호가 지금과 다르면 `session-changed: <옛 번호 | 없음 | 읽지 못함> -> <지금 번호>`
  interview_state.py migrate-legacy --session <sid> --topic <kebab> [--seed <경로>] [--date D] [--cwd <dir>]
    rc: 0 옮김 · 1 옮길 옛 파일 없음 · 2 자리 거부(링크 포함)/대상 이미 있음/작업 트리를 확인하지 못함(옛 파일을 못 찾았거나 `--seed` 가 있을 때) · 3 읽기/쓰기 실패(옛 파일 그대로) 또는 옛 파일 삭제 실패
  interview_state.py finish --state <절대경로>
    상태 파일 머리의 `finished` 칸을 `yes` 로 바꾼다(칸이 없으면 더한다). rc: 0 적었거나 이미 `yes` · 2 적지 못함(파일은 그대로, 까닭은 stderr 한 줄)
"""
from __future__ import annotations

import argparse
import os
import re
import stat
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy_names  # noqa: E402
import record_source  # noqa: E402
from legacy_names import CONTEXT_STATE, INTENT_SEED, kind_matches  # noqa: E402
from state_path import (  # noqa: E402
    FINISHED_KEY, OUTSIDE_REASONS, SESSION_PATTERN, context_finished, find_state_root, finished_lines, finished_value,
    frontmatter_scalars, git_tree, head_lines, inside_root, intent_dirs, interview_state_path, physical_cwd_prefix, said_at, shown, state_root, state_text, stdout_utf8, worktree_root,
)
from gc_common import root_escapes  # noqa: E402

LEGACY_NAME = "state.local.md"
SEED_REFUSED = "옛 seed 로는 시작하지 않는다 — /spec-distill:intent-sync 로 새 기록을 만든다. 이미 시작한 일이면 {0}"
FINISHED_BY_FIELD = ("이미 끝난 컨텍스트 쌓기다 — 상태 파일 머리에 finished: yes 가 있다. "
                     "brief · audit · 상태 파일 가운데 커밋되지 않은 것이 있으면 직접 커밋한다")
FINISHED_BY_BRIEF = ("끝난 컨텍스트 쌓기로 본다 — 상태 파일 머리에서 finished 를 yes 나 no 하나로 읽지 못했고 brief 가 있다. "
                     "끝나지 않은 일이면 머리의 finished 를 no 한 줄로 두고 다시 부른다")
# 상태 파일 경로는 펜스의 셸 리터럴(`ARG_PATH='<경로>'`)에 붙는다 — 작업 트리 안 상대 경로는 이 글자만 받는다.
_SAFE_REL = re.compile(r"[\w./ -]+")
_UNSAFE_ROOT_CHARS = frozenset("'\x7f").union(chr(c) for c in range(0x20))   # 작업 트리 루트 경로에서 받지 않는 글자


def unsafe_name(path, root) -> str | None:
    """상태 파일 경로가 셸 리터럴에 붙여도 안전한 글자만 쓰는지 — 아니면 사유."""
    real_root = os.path.realpath(str(root))
    rel = os.path.relpath(str(path), real_root)
    if not real_root or _UNSAFE_ROOT_CHARS.intersection(real_root) or not _SAFE_REL.fullmatch(rel):
        return "허용 글자(글자 · 숫자 · 공백 · . _ - /) 밖의 이름이다 — 셸에 붙이지 않는다"
    return None


def seed_rel(seed: str) -> str:
    real = os.path.realpath(seed)
    root, _ = worktree_root(os.path.dirname(real))
    return os.path.relpath(real, os.path.realpath(str(root)))


def legacy_state(sid: str, cwd: str | None) -> tuple[Path | None, str | None]:
    """(옛 진행 기록, 알림 줄). 알림 줄은 못 찾았는데 없다고 할 수 없을 때만 있다 — git 이 답하지 않으면 레포의 맨 위를 몰라
    부른 폴더에서만 찾는다."""
    if not sid or not SESSION_PATTERN.fullmatch(sid):
        return None, None
    root, answered = find_state_root(cwd)
    p = root / sid / LEGACY_NAME
    leg = p if p.is_file() else None
    if leg or answered:
        return leg, None
    _top, kind, said = git_tree(cwd)
    if kind == "not_repo":
        return None, None
    return None, "[spec-distill] 작업 트리를 확인하지 못해 옛 진행 기록이 있는지 확인하지 못했다 — {0}".format(
        said or "git 이 처음 물었을 때 답하지 못했다(다시 물었을 때는 답했다)")


def sibling_reason(state, root) -> str | None:
    """상태 파일 짝 brief(`<줄기>.md`) · audit(`<줄기>.audit.md`) 중 링크(끊긴 것 포함)이거나 작업 트리 밖인 것의 사유."""
    stem = str(state)[:-len(".state.md")]
    for q in (stem + ".md", stem + ".audit.md"):
        why = inside_root(q, root)
        if why:
            return "{0}: {1}".format(os.path.basename(q), why)
    return None


def tree_rel(path: str, cwd: str | None) -> tuple[str | None, str | None]:
    """(작업 트리 루트 기준 상대 경로, None) — 경로가 링크를 거치거나 작업 트리 밖이면 (None, 사유).
    «작업 트리» 는 경로 자기 폴더가 속한 트리다 — 호출한 쪽(cwd)의 트리와 견주지 않는다. seed 와 기록이 같은 기준을 쓴다."""
    cwd = cwd or os.getcwd()
    abs_path = physical_cwd_prefix(os.path.abspath(os.path.join(cwd, path)), cwd)
    root, _ = worktree_root(os.path.dirname(abs_path))
    why = inside_root(abs_path, root)
    rel = None if why else seed_rel(abs_path)
    if rel is None or rel == ".." or rel.startswith(".." + os.sep) or os.path.isabs(rel):
        return None, why or "작업 트리 밖이다"
    return rel, None


def unchecked_tree_reason(path: str, cwd: str | None) -> str | None:
    """지금(cwd) 폴더나 가리킨 파일(기록 · 상태 파일 · seed)이 있는 폴더의 작업 트리를 확인하지 못했으면 git 의 말, 아니면 None.
    뒤의 확인들이 쓰는 `worktree_root` 는 git 의 실패를 «git 이 아니다» 로 읽어, 견준 적 없는 까닭을 댄다.
    가리킨 파일의 폴더가 링크를 거치면 그 폴더에서 git 이 한 말은 싣지 않는다 — 링크 너머의 경로가 들어 있을 수 있다."""
    cwd = cwd or os.getcwd()
    _root, kind, said = git_tree(cwd)
    if kind == "unknown":
        return said
    folder = os.path.dirname(physical_cwd_prefix(os.path.abspath(os.path.join(cwd, path)), cwd))
    _root, kind, said = git_tree(folder)
    if kind != "unknown":
        return None
    return said_at(folder, said)


def nongit_record_reason(path: str, cwd: str | None) -> str | None:
    """git 이 아닌 cwd 에서 기록이 끝맺음이 찾을 자리에 없으면 사유, 있으면(또는 git 이면) None. 기록 갈래만 쓴다.
    git 이 아니면 진입의 `record=` 는 기록 자기 폴더 기준(파일 이름)이고, 끝맺음(`record_source.recorded`)은 그 값을
    상태 파일이 있는 폴더 기준으로 푼다. 상태 파일은 cwd 아래 의도 폴더에 생기므로, 기록이 그 폴더 바로 아래에 있을 때만
    두 쪽이 같은 파일을 가리킨다 — 다른 폴더의 기록을 받으면 끝맺음이 그 파일을 못 찾거나 같은 이름의 다른 기록을 싣는다."""
    cwd = cwd or os.getcwd()
    root, is_git = worktree_root(cwd)
    if is_git:
        return None
    new_d, _old_d, why = intent_dirs(root, False)
    if new_d is None:
        return why
    abs_path = physical_cwd_prefix(os.path.abspath(os.path.join(cwd, path)), cwd)
    if os.path.realpath(os.path.dirname(abs_path)) != os.path.realpath(str(new_d)):
        return "git 이 아닌 폴더에서는 의도 폴더 {0} 바로 아래의 기록만 끝맺음이 상태 파일 옆에서 같은 파일로 찾는다".format(new_d)
    return None


def foreign_tree_reason(path: str, cwd: str | None) -> str | None:
    """경로의 작업 트리가 지금(cwd) 작업 트리와 다르면 사유, 같으면 None.
    상태 파일은 cwd 의 작업 트리에 만들어지고 `intent_record:` 도 그 트리 루트 기준으로 풀리므로, 다른 트리의 기록은 못 싣는다.
    git 이면 두 루트의 실제 경로가 같아야 한다(링크된 worktree · 하위 폴더 cwd 를 갈라 본다). git 이 아니면(루트가 cwd 자신)
    기록도 git 이 아니고 cwd 아래에 있어야 한다."""
    cwd = cwd or os.getcwd()
    abs_path = physical_cwd_prefix(os.path.abspath(os.path.join(cwd, path)), cwd)
    cwd_root, cwd_git = worktree_root(cwd)
    rec_root, rec_git = worktree_root(os.path.dirname(abs_path))
    real_cwd_root = os.path.realpath(str(cwd_root))
    if cwd_git and rec_git:
        same = os.path.realpath(str(rec_root)) == real_cwd_root
    elif not cwd_git and not rec_git:
        same = os.path.realpath(abs_path).startswith(real_cwd_root + os.sep)
    else:
        same = False
    return None if same else "지금 작업 트리 {0} 밖이다".format(real_cwd_root)


def reject(arg: str, why: str) -> int:
    """거절 판결 줄을 내고 rc 2 를 돌려준다. 인자의 줄바꿈은 접는다 — 인자의 둘째 줄이 마지막 줄(판결)로 읽히지 않는다."""
    print(" ".join("context-state: REJECT {0} ({1})".format(shown(arg), why).splitlines()))
    return 2


def refuse_seed(arg: str, cwd: str | None, unchecked: str | None = None) -> int:
    """옛 seed 로 부른 진입 — 시작하지 않고, 그 seed 로 시작한 끝나지 않은 상태 파일을 `candidate:` 로 알린다. 쓰는 것은 없다.
    작업 트리를 확인하지 못했거나 seed 가 링크 · 지금 작업 트리 밖이면 후보를 찾지 않는다. 다른 작업 트리의 seed 면 그 트리에서
    부르라고 하고, 어느 작업 트리에도 없는 seed 면 가리킬 트리가 없으므로 정해진 글자 그대로다.
    unchecked 는 `legacy_state` 의 알림 줄이다 — 작업 트리를 확인하지 못했으면 아래 줄이 같은 말을 하므로 내지 않는다."""
    cwd = cwd or os.getcwd()
    folder = os.path.dirname(physical_cwd_prefix(os.path.abspath(os.path.join(cwd, arg)), cwd))
    how = "그 상태 파일의 경로로 부른다"
    said = unchecked_tree_reason(arg, cwd)
    if unchecked and not said:
        print(unchecked, file=sys.stderr)
    if said:
        print("[spec-distill] 작업 트리를 확인하지 못해 후보를 찾지 않았다 — {0}".format(said), file=sys.stderr)
    elif foreign_tree_reason(arg, cwd):
        if worktree_root(folder)[1]:
            how = "그 seed 가 있는 작업 트리에서 상태 파일의 경로로 부른다"
    else:
        rel, _why = tree_rel(arg, cwd)
        for c in resume_candidates(arg, rel) if rel is not None else []:
            print("candidate: {0}".format(shown(c)))
    return reject(arg, SEED_REFUSED.format(how))


def seed_value(seed: str, cwd: str | None) -> str:
    """상태 파일 `seed:` 값 — seed 가 링크이거나 그 작업 트리 밖이면 `없음`(사유 한 줄은 stderr)."""
    rel, why = tree_rel(seed, cwd)
    if rel is None:
        print("[spec-distill] seed 가 링크이거나 작업 트리 밖이다 — seed 를 없음으로 적는다: {0} ({1})".format(
            seed, why), file=sys.stderr)
        return "없음"
    return rel


def _candidate_dirs(real_dir: str, root, is_git: bool) -> list[Path]:
    """seed 의 폴더 · 새 의도 폴더 · 옛 의도 폴더 — 실제 경로로 겹침을 뺀 합집합(순서 유지). 설정이 깨졌으면 seed 의 폴더만."""
    new, old, _why = intent_dirs(root, is_git)
    out, seen = [], set()
    for d in (Path(real_dir), new, old):
        if d is None or os.path.realpath(str(d)) in seen:
            continue
        seen.add(os.path.realpath(str(d)))
        out.append(d)
    return out


def resume_candidates(seed: str, want: str, key: str = "seed") -> list[Path]:
    """`key` 칸(seed 는 `seed`, 기록은 `record_source.STATE_KEY`)이 `want` 인 끝나지 않은 상태 파일."""
    real_dir = os.path.dirname(os.path.realpath(seed))
    root, is_git = worktree_root(real_dir)
    found = sorted(p for d in _candidate_dirs(real_dir, root, is_git)
                   for suffix in legacy_names.state_suffixes() for p in d.glob("*" + suffix))
    out = []
    for p in found:
        if inside_root(p, root):   # 링크이거나 작업 트리 밖이면 후보로 내지 않는다
            continue
        fm = frontmatter_scalars(p) or {}
        if not kind_matches(fm.get("type"), CONTEXT_STATE) or fm.get(key) != want:
            continue   # 다른 일의 파일 — 아래의 «뺐다» 알림을 내지 않는다
        why = unsafe_name(p, root)
        if why:
            print("[spec-distill] 이어 갈 후보에서 뺐다 — {0!r} ({1})".format(str(p), why), file=sys.stderr)
            continue
        why = sibling_reason(p, root)
        if why:   # 짝 brief · audit 가 링크면 끝낼 때의 쓰기가 그 링크를 따라간다
            print("[spec-distill] 이어 갈 후보에서 뺐다 — {0} ({1})".format(p, why), file=sys.stderr)
            continue
        if context_finished(p):
            continue
        out.append(p)
    return out


def resume_notes(state: str, fm: dict, session: str) -> None:
    """`RESUME` 앞 줄 — 있는 결과 문서(`brief:`)와 상태 파일의 세션 번호가 지금과 다르다는 것(`session-changed:`)."""
    brief = state[:-len(".state.md")] + ".md"
    if os.path.lexists(brief):
        print("brief: {0}".format(shown(brief)))
    if not SESSION_PATTERN.fullmatch(session or ""):
        print("[spec-distill] 지금 세션 번호를 몰라 상태 파일의 번호와 견주지 못했다", file=sys.stderr)
        return
    was = fm.get("session_id") or "없음"
    if was != session:
        known = was == "없음" or SESSION_PATTERN.fullmatch(was)
        print("session-changed: {0} -> {1}".format(was if known else "읽지 못함", session))


def cmd_entry(a) -> int:
    arg = a.arg or ""
    if arg.endswith(".state.md"):
        cwd = a.cwd or os.getcwd()
        abs_arg = physical_cwd_prefix(os.path.abspath(os.path.join(cwd, arg)), cwd)
        root, is_git = worktree_root(cwd)
        why = inside_root(abs_arg, root)
        if why:
            said = unchecked_tree_reason(arg, cwd) if why in OUTSIDE_REASONS and not is_git else None
            if said:   # git 이 거부하면 루트가 cwd 자신이라, 그 밖에 있어도 작업 트리 밖인지는 모른다
                why = "작업 트리를 확인하지 못했다 — {0}".format(said)
            return reject(arg, why)
        why = unsafe_name(abs_arg, root)
        if why:
            return reject(repr(arg), why)
        why = sibling_reason(abs_arg, root)
        if why:
            return reject(arg, why)
        fm = frontmatter_scalars(abs_arg)
        have = None if fm is None else fm.get("type")
        if not kind_matches(have, CONTEXT_STATE):
            return reject(arg, "type: {0}".format("읽지 못함" if fm is None else have or "없음"))
        text = state_text(abs_arg)
        if context_finished(abs_arg, text):
            return reject(arg, FINISHED_BY_FIELD if finished_value(text) == "yes" else FINISHED_BY_BRIEF)
        resume_notes(abs_arg, fm, a.session)
        print("context-state: RESUME {0}".format(shown(abs_arg)))
        return 0
    leg, unchecked = legacy_state(a.session, a.cwd)
    if leg is not None:
        print("context-state: LEGACY {0}".format(shown(leg)))
        return 0
    if arg and record_source.is_record(arg):
        said = unchecked_tree_reason(arg, a.cwd)
        if said:
            return reject(arg, "작업 트리를 확인하지 못했다 — {0}".format(said))
        if unchecked:   # 옛 기록을 찾을 때의 git 부름만 실패했다
            print(unchecked, file=sys.stderr)
        rel, why = tree_rel(arg, a.cwd)
        if rel is None:
            return reject(arg, "기록 파일이 링크이거나 작업 트리 밖이다 — {0}".format(why))
        why = foreign_tree_reason(arg, a.cwd)
        if why:   # 다른 작업 트리의 기록 — 상태 파일은 이 트리에 생겨 끝낼 때 그 기록을 못 찾거나 엉뚱한 기록을 싣는다
            return reject(arg, "기록 파일이 다른 작업 트리에 있다 — {0}".format(why))
        why = nongit_record_reason(arg, a.cwd)
        if why:   # 진입이 받은 기록은 끝맺음이 같은 파일로 찾아야 한다
            return reject(arg, "기록 파일이 의도 폴더 바로 아래에 있지 않다 — {0}".format(why))
        cands = resume_candidates(arg, rel, record_source.STATE_KEY)
        if cands:
            for c in cands:
                print("candidate: {0}".format(shown(c)))
            print("context-state: ASK")
            return 0
        topic = legacy_names.seed_topic(os.path.basename(arg))
        if topic:
            print("context-state: NEW-RECORD {0}-brief record={1}".format(topic, shown(rel)))
            return 0
        print("[spec-distill] 기록 이름에서 주제를 떼지 못했다 — 첫 라운드에서 정한다: {0} (record={1})".format(arg, rel),
              file=sys.stderr)
        print("context-state: NEW")
        return 0
    if arg and kind_matches((frontmatter_scalars(arg) or {}).get("type"), INTENT_SEED):
        return refuse_seed(arg, a.cwd, unchecked)
    if arg and os.path.isfile(arg) and frontmatter_scalars(arg) is None:
        # 머리를 읽지 못했다(권한 · UTF-8 아님) — 기록 · seed 가 아니라고 확인한 것이 아니다. 판결은 그대로 두고 사실을 알린다.
        print("[spec-distill] 진입 인자의 머리를 읽지 못했다(권한이 없거나 UTF-8 이 아니다) — 기록 · seed 인지 확인하지 못했다: {0}".format(arg),
              file=sys.stderr)
    if unchecked:
        print(unchecked, file=sys.stderr)
    print("context-state: NEW")
    return 0


def migrate_refusal(seed: str, cwd: str | None) -> str | None:
    """`unchecked_tree_reason` 과 같다. 다만 seed 의 폴더가 없으면 지금(cwd) 폴더만 본다 — 없는 폴더에 git 이 들어가지 못한 것은 거부가 아니다."""
    cwd = cwd or os.getcwd()
    try:
        os.stat(os.path.dirname(os.path.abspath(os.path.join(cwd, seed))))
    except (FileNotFoundError, NotADirectoryError):
        return git_tree(cwd)[2] or None
    except OSError:
        pass   # 폴더가 있는지 모른다(권한 · 자기를 가리키는 링크) — 아래에서 git 이 들어가지 못한 까닭을 낸다
    return unchecked_tree_reason(seed, cwd)


def cmd_migrate(a) -> int:
    leg, unchecked = legacy_state(a.session, a.cwd)
    if leg is None:
        print(unchecked or "[spec-distill] 옮길 옛 진행 기록이 없다", file=sys.stderr)
        return 2 if unchecked else 1
    root = state_root(a.cwd)
    if (leg.is_symlink() or root_escapes(root, "spec-distill")
            or inside_root(leg, root.parent.parent)):
        print("[spec-distill] 옛 진행 기록이 링크이거나 상태 루트가 링크를 거친다 — 옮기지 않는다: {0}".format(leg),
              file=sys.stderr)
        return 2
    said = migrate_refusal(a.seed, a.cwd) if a.seed else None
    if said:   # `seed:` 에 적을 상대 경로를 정하지 못한다 — 틀린 경로를 적고 옛 기록을 지우면 되돌릴 수 없다
        print("[spec-distill] 작업 트리를 확인하지 못해 옮기지 않았다 — {0}".format(said), file=sys.stderr)
        return 2
    path, msgs = interview_state_path(a.topic, a.date, a.cwd)
    for m in msgs:
        print(m, file=sys.stderr)
    if path is None:
        return 2
    if path.exists() or path.is_symlink():
        print("[spec-distill] 옮길 자리에 이미 파일이 있다 — {0}. 덮어쓰지 않는다.".format(path), file=sys.stderr)
        return 2
    tmp = path.with_name("." + path.name + ".tmp")
    try:
        text = leg.read_text(encoding="utf-8")
        head = "type: {0}\nseed: {1}\n".format(CONTEXT_STATE, seed_value(a.seed, a.cwd) if a.seed else "없음")
        new = "---\n" + head + text[4:] if text.startswith("---\n") else "---\n" + head + "---\n" + text
        path.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(str(tmp), os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
        with os.fdopen(fd, "wb") as fh:
            fh.write(new.encode("utf-8"))
        os.replace(str(tmp), str(path))
    except (OSError, UnicodeError) as e:
        if not isinstance(e, FileExistsError):  # 남이 놓은 tmp 는 지우지 않는다
            try:
                tmp.unlink()
            except OSError:
                pass
        print("[spec-distill] 옛 진행 기록을 옮기지 못했다 — {0}".format(e), file=sys.stderr)
        return 3
    try:
        leg.unlink()
    except OSError as e:
        print("[spec-distill] 새 파일은 자리에 놓였다 — {0}. 옛 파일 {1} 은 손으로 지워야 한다 ({2}).".format(
            path, leg, e), file=sys.stderr)
        return 3
    print("[spec-distill] 옛 위치의 진행 기록을 docs 로 옮겼다 — {0}".format(shown(path)))
    return 0


def with_finished(text: str) -> tuple[str | None, str | None]:
    """(머리의 `finished` 가 `yes` 인 글, None). 어디를 고칠지 하나로 정하지 못하면 (None, 까닭) — 이미 `yes` 면 받은 글 그대로다."""
    end = head_lines(text)[1]
    if end is None:
        return None, "맨 앞의 --- 블록이 없거나 닫히지 않았다"
    found = finished_lines(text)
    if len(found) > 1:
        return None, "머리에 {0} 칸이 {1}줄 있다".format(FINISHED_KEY, len(found))
    if found:
        at, line, value, note = found[0]
        if value == "yes":
            return text, None
        return "{0}{1}: yes{2}{3}".format(text[:at], FINISHED_KEY, note, text[at + len(line):]), None
    eol = "\r\n" if text[:text.index("\n")].endswith("\r") else "\n"
    return "{0}{1}: yes{2}{3}".format(text[:end], FINISHED_KEY, eol, text[end:]), None


def finish_problem(path: Path) -> str | None:
    """상태 파일에 `finished: yes` 를 적는다. 적었거나 이미 그러면 None, 못 적었으면 까닭 — 그때 파일은 원래 바이트 그대로다."""
    tmp = None
    try:
        mode = os.lstat(str(path)).st_mode
        if not stat.S_ISREG(mode):
            return "보통 파일이 아니다"
        text = path.read_bytes().decode("utf-8")
        new, why = with_finished(text)
        if new is None or new == text:
            return why
        fd, tmp = tempfile.mkstemp(prefix=".finished-", suffix=".tmp", dir=str(path.parent))
        with os.fdopen(fd, "wb") as fh:
            fh.write(new.encode("utf-8"))
            os.fchmod(fh.fileno(), stat.S_IMODE(mode))
        os.replace(tmp, str(path))
        tmp = None
        return None
    except UnicodeDecodeError:
        return "UTF-8 로 읽지 못했다"
    except OSError as exc:
        return exc.strerror or type(exc).__name__
    finally:
        if tmp is not None:   # 이번에 만든 것만 지운다
            try:
                os.unlink(tmp)
            except OSError:
                pass


def cmd_finish(a) -> int:
    why = finish_problem(Path(a.state))
    if why is None:
        return 0
    print(" ".join("[spec-distill] 상태 파일에 finished: yes 를 적지 못했다 — {0}: {1}".format(why, a.state).splitlines()), file=sys.stderr)
    return 2


def main(argv=None) -> int:
    stdout_utf8()
    p = argparse.ArgumentParser(prog="interview_state.py")
    sp = p.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("entry")
    x.add_argument("--arg", default="")
    x.add_argument("--session", default="")
    x.add_argument("--cwd", default=None)
    x.set_defaults(fn=cmd_entry)
    x = sp.add_parser("migrate-legacy")
    x.add_argument("--session", required=True)
    x.add_argument("--topic", required=True)
    x.add_argument("--seed", default=None)
    x.add_argument("--date", default=None)
    x.add_argument("--cwd", default=None)
    x.set_defaults(fn=cmd_migrate)
    x = sp.add_parser("finish")
    x.add_argument("--state", required=True)
    x.set_defaults(fn=cmd_finish)
    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
