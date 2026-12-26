#!/usr/bin/env python3
"""spec-distill — 컨텍스트 쌓기 상태 파일(`<줄기>-context.state.md` 와 옛 꼴 이름)의 진입 판정 · 옛 자리 이월 · seed audit 이름 되찾기.

CLI (판결은 stdout 마지막 줄):
  interview_state.py entry --arg <경로|""> --session <sid> [--cwd <dir>]
  interview_state.py migrate-legacy --session <sid> --topic <kebab> [--seed <경로>] [--date D] [--cwd <dir>]
    rc: 0 옮김 · 1 옮길 옛 파일 없음 · 2 자리 거부(링크 포함)/대상 이미 있음 · 3 읽기/쓰기 실패(옛 파일 그대로) 또는 옛 파일 삭제 실패
  interview_state.py seed-audit-for-session --session <sid> [--topic <kebab>] [--cwd <dir>]
    rc: 0 이름 하나 · 1 없음 · 2 둘 이상 · 3 의도 폴더를 정하지 못함(레포 설정이 깨짐)
    새 의도 폴더에서만 찾는다(옛 폴더는 보지 않는다). --topic 이면 그 주제(`<날짜>-<주제>-intent`)의 audit 만 센다 — 다른 주제의 것만 있으면 알리고 1.
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy_names  # noqa: E402
import record_source  # noqa: E402
from legacy_names import CONTEXT_STATE, INTENT_SEED, INTENT_SEED_AUDIT, kind_matches  # noqa: E402
from state_path import (  # noqa: E402
    SESSION_PATTERN, frontmatter_scalars, git_tree, inside_root, intent_dirs, interview_state_path,
    physical_cwd_prefix, state_root, worktree_root,
)
from gc_common import root_escapes  # noqa: E402

LEGACY_NAME = "state.local.md"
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


def legacy_state(sid: str, cwd: str | None) -> Path | None:
    if not sid or not SESSION_PATTERN.fullmatch(sid):
        return None
    p = state_root(cwd) / sid / LEGACY_NAME
    return p if p.is_file() else None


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
    """지금(cwd) 폴더나 기록이 있는 폴더의 작업 트리를 확인하지 못했으면 git 의 말, 아니면 None. 기록 갈래만 쓴다.
    뒤의 확인들이 쓰는 `worktree_root` 는 git 의 실패를 «git 이 아니다» 로 읽어, 견준 적 없는 까닭을 댄다."""
    cwd = cwd or os.getcwd()
    abs_path = physical_cwd_prefix(os.path.abspath(os.path.join(cwd, path)), cwd)
    for d in (cwd, os.path.dirname(abs_path)):
        _root, kind, said = git_tree(d)
        if kind == "unknown":
            return said
    return None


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
    """경로의 작업 트리가 지금(cwd) 작업 트리와 다르면 사유, 같으면 None. 기록 갈래만 쓴다 — seed 는 견주지 않는다.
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
        if p.with_name(p.name[:-len(".state.md")] + ".md").exists():
            continue
        out.append(p)
    return out


def cmd_entry(a) -> int:
    arg = a.arg or ""
    if arg.endswith(".state.md"):
        cwd = a.cwd or os.getcwd()
        abs_arg = physical_cwd_prefix(os.path.abspath(os.path.join(cwd, arg)), cwd)
        root, _ = worktree_root(cwd)
        why = inside_root(abs_arg, root)
        if why:
            print("context-state: REJECT {0} ({1})".format(arg, why))
            return 2
        why = unsafe_name(abs_arg, root)
        if why:
            print("context-state: REJECT {0!r} ({1})".format(arg, why))
            return 2
        why = sibling_reason(abs_arg, root)
        if why:
            print("context-state: REJECT {0} ({1})".format(arg, why))
            return 2
        fm = frontmatter_scalars(abs_arg)
        have = None if fm is None else fm.get("type")
        if not kind_matches(have, CONTEXT_STATE):
            print("context-state: REJECT {0} (type: {1})".format(arg, have or "없음"))
            return 2
        if os.path.exists(abs_arg[:-len(".state.md")] + ".md"):
            print("context-state: REJECT {0} (이미 끝난 컨텍스트 쌓기다 — brief 가 있다)".format(arg))
            return 2
        print("context-state: RESUME {0}".format(abs_arg))
        return 0
    leg = legacy_state(a.session, a.cwd)
    if leg is not None:
        print("context-state: LEGACY {0}".format(leg))
        return 0
    if arg and record_source.is_record(arg):
        said = unchecked_tree_reason(arg, a.cwd)
        if said:
            print("context-state: REJECT {0} (작업 트리를 확인하지 못했다 — {1})".format(arg, said))
            return 2
        rel, why = tree_rel(arg, a.cwd)
        if rel is None:   # seed 는 `없음` 으로 적고 이어 가지만, 기록은 판결로 멈춘다
            print("context-state: REJECT {0} (기록 파일이 링크이거나 작업 트리 밖이다 — {1})".format(arg, why))
            return 2
        why = foreign_tree_reason(arg, a.cwd)
        if why:   # 다른 작업 트리의 기록 — 상태 파일은 이 트리에 생겨 끝낼 때 그 기록을 못 찾거나 엉뚱한 기록을 싣는다
            print("context-state: REJECT {0} (기록 파일이 다른 작업 트리에 있다 — {1})".format(arg, why))
            return 2
        why = nongit_record_reason(arg, a.cwd)
        if why:   # 진입이 받은 기록은 끝맺음이 같은 파일로 찾아야 한다
            print("context-state: REJECT {0} (기록 파일이 의도 폴더 바로 아래에 있지 않다 — {1})".format(arg, why))
            return 2
        cands = resume_candidates(arg, rel, record_source.STATE_KEY)
        if cands:
            for c in cands:
                print("candidate: {0}".format(c))
            print("context-state: ASK")
            return 0
        topic = legacy_names.seed_topic(os.path.basename(arg))
        if topic:
            print("context-state: NEW-RECORD {0}-brief record={1}".format(topic, rel))
            return 0
        print("[spec-distill] 기록 이름에서 주제를 떼지 못했다 — 첫 라운드에서 정한다: {0} (record={1})".format(arg, rel),
              file=sys.stderr)
        print("context-state: NEW")
        return 0
    if arg and kind_matches((frontmatter_scalars(arg) or {}).get("type"), INTENT_SEED):
        sv = seed_value(arg, a.cwd)
        cands = [] if sv == "없음" else resume_candidates(arg, sv)
        if cands:
            for c in cands:
                print("candidate: {0}".format(c))
            print("context-state: ASK")
            return 0
        topic = legacy_names.seed_topic(os.path.basename(arg))
        if topic:
            print("context-state: NEW-SEED {0}-brief seed={1}".format(topic, sv))
            return 0
        print("[spec-distill] seed 이름에서 주제를 떼지 못했다 — 첫 라운드에서 정한다: {0}".format(arg),
              file=sys.stderr)
    if arg and os.path.isfile(arg) and frontmatter_scalars(arg) is None:
        # 머리를 읽지 못했다(권한 · UTF-8 아님) — 기록 · seed 가 아니라고 확인한 것이 아니다. 판결은 그대로 두고 사실을 알린다.
        print("[spec-distill] 진입 인자의 머리를 읽지 못했다(권한이 없거나 UTF-8 이 아니다) — 기록 · seed 인지 확인하지 못했다: {0}".format(arg),
              file=sys.stderr)
    print("context-state: NEW")
    return 0


def cmd_migrate(a) -> int:
    leg = legacy_state(a.session, a.cwd)
    if leg is None:
        print("[spec-distill] 옮길 옛 진행 기록이 없다", file=sys.stderr)
        return 1
    root = state_root(a.cwd)
    if (leg.is_symlink() or root_escapes(root, "spec-distill")
            or inside_root(leg, root.parent.parent)):
        print("[spec-distill] 옛 진행 기록이 링크이거나 상태 루트가 링크를 거친다 — 옮기지 않는다: {0}".format(leg),
              file=sys.stderr)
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
    print("[spec-distill] 옛 위치의 진행 기록을 docs 로 옮겼다 — {0}".format(path))
    return 0


def cmd_seed_audit(a) -> int:
    root, is_git = worktree_root(a.cwd)
    d, _old, why = intent_dirs(root, is_git)
    if d is None:
        print(why, file=sys.stderr)
        return 3
    hits = []
    for p in sorted(q for tail in (legacy_names.SEED_TAIL, legacy_names.OLD_TAIL) for q in d.glob("*" + tail + ".audit.md")):
        fm = frontmatter_scalars(p) or {}
        if kind_matches(fm.get("type"), INTENT_SEED_AUDIT) and fm.get("session_id") == a.session:
            hits.append(p)
    if a.topic:
        # 이름에서 주제를 떼지 못하는 audit 은 주제를 모른다 — 다른 주제로 단정하지 않고 후보에 남긴다
        mine = [p for p in hits if not (m := legacy_names.seed_audit_topic(p.name)) or m == a.topic]
        if hits and not mine:
            print("[spec-distill] 이 세션에 다른 주제의 seed audit 이 있다 — 주제 {0} 는 새 이름으로 연다. 같은 회의를 잇는 "
                  "것이면 TOPIC 을 그 주제로 바꿔 다시 돌린다:".format(a.topic), file=sys.stderr)
            for h in hits:
                print("  {0}".format(h), file=sys.stderr)
        hits = mine
    if not hits:
        return 1
    if len(hits) > 1:
        print("[spec-distill] 이 세션의 seed audit 이 둘 이상이다 — 이름을 고르지 않고 멈춘다:", file=sys.stderr)
        for h in hits:
            print("  {0}".format(h), file=sys.stderr)
        return 2
    print(hits[0].name[:-len(".audit.md")])
    return 0


def main(argv=None) -> int:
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
    x = sp.add_parser("seed-audit-for-session")
    x.add_argument("--session", required=True)
    x.add_argument("--topic", default="")
    x.add_argument("--cwd", default=None)
    x.set_defaults(fn=cmd_seed_audit)
    a = p.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
