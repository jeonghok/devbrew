#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""spec_review_bundle.py — spec-review 의 `--bundle`: 정답 출처 확인 · 진입 번호 대조 · 승인 때 로드맵 위치와 이웃 결정.

명령줄:
  spec_review_bundle.py entry --spec <설계문서> [--bundle <묶음|brief|과제 파일>] --root <레포 루트>
  spec_review_bundle.py neighbors --bundle <묶음|과제 파일> --root <레포 루트>
  spec_review_bundle.py rejected --spec <설계문서> --root <레포 루트>

entry 의 마지막 줄은 `bundle-entry: PROCEED <정답 출처 절대경로 또는 ->` 이거나 `bundle-entry: REFUSE` 다.
`--bundle` 이 있으면 PROCEED 바로 앞 줄이 `번호 대조 경고 <N>개` 다. `--bundle` 은 리뷰어에게 가지 않는다 —
그 값이 설계문서 frontmatter `source_intent`(옛 기록은 옛 머리 키) 와 같은 파일인지 확인하고 진입 대조 · 로드맵 위치의 입력이 된다.
team 형식(AC16): 과제 파일(머리 `type: job`)을 받으면 진입 번호 대조는 같은 폴더의 번호 파일로 한다
(번호 파일이 없는 단순 작업은 건너뜀 한 줄).
neighbors 는 정답 출처가 에픽 묶음 · 과제 파일이 아니거나 그 에픽이 로드맵에 없으면 아무것도 내지 않는다.
이웃 가운데 읽지 못했거나 세지 못한 것이 있으면 두 형식 모두 「이웃 에픽의 결정」 줄이 「셀 수 없음」 과 그 사유(어느 에픽인지)를
낸다. 찾은 결정은 그 아래에 그대로 보인다. 알리는 것은 이 확인이 git 에 직접 물어 읽지 못한 것까지고,
상태 계산이 넘긴 것은 알리지 못한다.
직접 묻는 것은 셋이다 — 상태 계산의 목록에 없는 옛 형식 이웃의 문서(uncounted_neighbors), 이웃의 브랜치 끝(unread_tips — 커밋을
읽지 못한 끝과, 옛 형식에서 origin 끝이 다 들어 있다고 확인되지 않은 로컬 끝), 뒤 계획을 찾을 로드맵 사본(unread_later —
이 에픽을 뺀 머지된 에픽 전부와, 상태 계산이 세지 않은 문서가 기본 브랜치에서 읽히는 이웃(team 형식은 의존도 겹침도 없이 함께 갈 수
있는 과제만)이다.
뒤쪽은 머지를 알아보지 못한 것일 수 있어, 남아 있는 뒤 계획의 브랜치도 그 결정까지 읽었는지 확인하지 못했다고 낸다).
알리지 못한다고 아는 것은 여섯이다 — 머지된 이웃은 기본 브랜치만 읽어, 머지된 뒤 origin 에 더한 결정은 알리지 못한다.
에픽 블록을 읽지 못할 만큼 형식이 깨진 로드맵 사본에만 적힌 뒤 계획의 브랜치는 찾지 못한다.
브랜치가 여럿인 이웃(일부만 머지된 것 포함)은 상태 계산이 고른 한 브랜치의 끝만 읽는다.
권한 때문에 열지 못한 참조 파일은 git 이 오류 없이 없다고 답한다. 머리말이 닫히지 않은 설계문서는 이웃의 것으로 세지 않는다.
머지를 알아보지 못한 이웃 가운데 team 형식에서 의존이나 경로 예약 겹침이 있는 것과
옛 형식에서 squash 로 머지됐는데 첫 브랜치가 남은 것은 뒤 계획의 브랜치를 확인하지 않는다.
상태 계산이 세지 않았는데 읽히는 문서는 읽지 못한 것이 아니다 — 끝난 에픽인지 확인하지 못했다는 말을 그 이웃의 줄에 적고 결정을 보인다.
단계를 몰라 읽을 사본을 고르지 못한 이웃은 기본 브랜치의 사본으로 대신 읽지 않는다.
team 형식 로드맵에서 이웃의 결정은 그 과제 INTENT.md 의 `## 결정 기록` 줄 그대로다 — `- <종류> · <날짜> · 「…」` 꼴이고
넘김 확인만 `- 넘김 확인 · <준 에픽> · <8자> · <근거>`(날짜 칸 없음)다. 과제 파일이 없거나(어느 쪽에 없는지 댄다)
칸을 읽지 못하면 「셀 수 없음」 줄이다.
rejected 는 설계문서 `## 번호 대조` 표의 「기각」 행을 번호 수와 목록으로 낸다(승인 게이트 2단계 앞 글 — N18).
표 절이 없으면 아무것도 내지 않고, 표를 못 읽으면 「셀 수 없음」 줄이다 — 「없음」과 다르다.
종료 코드는 0 이다(사용법 오류만 2) — 판정은 줄이 말한다. 읽기만 한다(roadmap_status 의 읽기 전용 git 만 부른다).
"""
from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_bundle_coverage as cbc  # noqa: E402
import legacy_names  # noqa: E402
import roadmap_status as rs  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
from roadmap_model import FormatError, frontmatter, section_body, unquote  # noqa: E402

KINDS = ("epic-bundle",) + legacy_names.kinds(legacy_names.CONTEXT_BRIEF)
JOB_KIND = "job"
TASK_SKIP = "번호 대조 건너뜀 — 번호 파일이 없는 과제다(단순 작업)."
DECISION_LINE_RE = re.compile(r"- (?:[BU]\d+ · 결정 · |D\d+\.\d+ · )")
REJECTED_HEAD = "이 설계가 받지 않기로 한 번호(번호 대조의 기각)"


def _resolve(value: str, root: str) -> str:
    v = unquote(value.strip())
    if v.startswith("@"):
        v = v[1:]
    return os.path.realpath(v if os.path.isabs(v) else os.path.join(root, v))


def _read(path: str):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (OSError, UnicodeDecodeError):
        return None


def entry(spec: str, bundle: str, root: str) -> list:
    if not bundle:
        return ["번호 대조 건너뜀 — --bundle 없이 불렸다(정답 출처 확인과 진입 번호 대조를 하지 않는다).",
                "bundle-entry: PROCEED -"]

    def refuse(why):
        return ["[spec-distill] --bundle '%s' 을 정답 출처로 쓸 수 없다 — %s." % (bundle, why),
                "bundle-entry: REFUSE"]

    bpath = _resolve(bundle, root)
    if not os.path.isfile(bpath):
        return refuse("파일이 없다")
    btext = _read(bpath)
    if btext is None:
        return refuse("파일을 읽지 못했다")
    bmeta = frontmatter(btext)
    kind = unquote(bmeta.get("type", ""))
    if kind not in KINDS and kind != JOB_KIND:
        named = [k for k in KINDS if k not in legacy_names.OLD_KIND.values()] + [JOB_KIND]   # 옛 이름은 읽되 대지 않는다
        return refuse("frontmatter type 이 epic-bundle · %s 가 아니다(%s) — 받는 종류는 %s"
                      % (legacy_names.CONTEXT_BRIEF, kind or "없음", " · ".join(named)))
    spath = _resolve(spec, root)
    stext = _read(spath)
    if stext is None:
        return refuse("설계문서를 읽지 못했다: %s" % spec)
    src = unquote(legacy_names.source_of(frontmatter(stext)))
    if not src:
        return refuse("설계문서 frontmatter 에 %s 가 없다" % legacy_names.HEAD_KEY)
    if _resolve(src, root) != bpath:
        return refuse("설계문서 %s(%s) 와 다른 파일이다" % (legacy_names.HEAD_KEY, src))
    if kind == JOB_KIND:
        text, warnings, ask = _job_coverage(bpath, unquote(bmeta.get("kind", "")), spath)
        return [text] + (["질문 줄: " + ask] if ask else []) + [
            "번호 대조 경고 %d개" % warnings, "bundle-entry: PROCEED %s" % bpath]
    result = cbc.coverage(bpath, spath)
    ask = cbc.short_line(result)
    return [cbc.render(result)] + (["질문 줄: " + ask] if ask else []) + [
        "번호 대조 경고 %d개" % cbc.warning_count(result), "bundle-entry: PROCEED %s" % bpath]


def _job_coverage(intent_path: str, job_kind: str, spec_path: str) -> tuple:
    """과제 파일의 진입 번호 대조 — (글, 경고 수, 질문 줄 — 경고가 없으면 빈 글). 같은 폴더의 번호 파일이 정답 출처다.
    번호 파일이 없으면 단순 작업(kind: task)은 건너뛰고, 그 밖의 과제는 검사 불가(경고 1)다 — 0 으로 내지 않는다."""
    sources = os.path.join(os.path.dirname(intent_path), team_layout.SOURCES_FILE)
    if not os.path.isfile(sources):
        if job_kind == team_files.KIND_TASK:
            return TASK_SKIP, 0, ""
        return (("번호 대조 검사 불가 — kind: %s 과제인데 번호 파일이 없다: %s" % (job_kind or "없음", sources)), 1,
                "번호 대조 경고 1개: 검사 불가")
    result = cbc.coverage(sources, spec_path)
    return cbc.render(result), cbc.warning_count(result), cbc.short_line(result)


def _line(b: dict) -> str:
    ex = b.get("extras") or {}
    extra = ["%s %s" % (k, ex[k]) for k in ("크기", "순서 이유") if k in ex]
    return "%s %s — %s · %s%s" % (b["id"], b["title"], b["stage"], b["reason"],
                                  (" · " + " · ".join(extra)) if extra else "")


def _in_tree(git, tree: str, path: str):
    """그 트리에서 경로의 종류(`blob` · 폴더면 `tree`) · 거짓(없다고 확인됨) · None(트리를 읽지 못했다. failures 에 남는다).
    위 폴더의 트리를 읽지 못해도 cat-file 은 「경로 없음」 이라 해서 git.absent 로는 가를 수 없다."""
    rc, out, err = git.run_err("ls-tree", "--full-tree", tree, "--", *rs._top_literal([path.rstrip("/")]),
                               env=git.pathspec_env())
    if rc != 0:
        git.fail("ls-tree", rc, err)
        return None
    return bool(out) and out.split()[1]


def _tree(b: dict, main):
    """이웃의 결정을 읽을 트리. 기본 브랜치도 브랜치 끝도 모르면 None 이다. 끝을 고르지 못해 단계를 모르는 이웃도 None 이다 —
    기본 브랜치의 사본은 브랜치에서 갱신되기 전의 것일 수 있다."""
    if b["stage"] == "머지됨":
        return main
    return b.get("tip") or (None if b["stage"] == "알 수 없음" else main)


def _where(tree: str, main) -> str:
    return "기본 브랜치" if tree == main else "그 에픽의 브랜치 끝"


def _doc(fields: dict) -> tuple:
    """(목적격, 주격) — 로드맵이 `산출물` 로 적은 파일은 설계문서가 아닐 수 있다."""
    return ("산출물을", "산출물이") if "산출물" in fields else ("설계문서를", "설계문서가")


def _errors(err: str, *also) -> str:
    """git 의 표준 오류 가운데 읽지 못했다는 줄 — 온전한 레포에서도 .gitattributes 의 문법 경고나 추적 출력(GIT_TRACE)이 섞인다."""
    return "\n".join(sorted(l for l in err.splitlines() if l.startswith(("error:", "fatal:") + also)))


def _end(git, ref: str) -> tuple:
    """(그 참조의 커밋 | None, 읽지 못한 사유 | None). 둘 다 None 이면 참조가 없는 것이다."""
    rc, _out, err = git.run_err("rev-parse", "--verify", "--quiet", ref)
    if rc == 0:   # 참조가 가리키는 커밋이 없거나 손상돼도 여기까지는 0 이다
        commit = git.commit(ref)
        return commit, None if commit else "의 커밋을 읽지 못했다"
    bad = _errors(err, "warning: ignoring broken ref", "warning: ignoring dangling symref")   # 깨진 참조는 없는 참조처럼 1 로 끝나고 이 경고만 다르다
    if rc == 1 and not bad:
        return None, None
    git.fail("rev-parse", rc, bad or err)
    return None, "가 있는지 확인하지 못했다(%s)" % git.failures.pop()


def unread_tips(git, blocks: list, near: set, team: bool) -> list:
    """이웃의 브랜치 끝 가운데 읽지 못한 것의 사유. 상태 계산은 커밋을 읽지 못한 끝을 없는 끝으로 친다(두 형식 모두).
    옛 형식의 상태 계산은 로컬 끝을 먼저 읽으므로(team 은 read_tip 이 가른다) origin 끝이 그 안에 다 있다고 확인되지 않은 것도 낸다."""
    out = []
    for b in blocks:
        for st in (b.get("branch_states") or []) if b["id"] in near else []:
            br, tip = st["branch"], st["tip"]
            (_local, local_bad), (remote, remote_bad) = _end(git, "refs/heads/" + br), _end(git, "refs/remotes/origin/" + br)
            bad = [("로컬 " + br, local_bad), ("origin/" + br, remote_bad)]
            out += ["%s %s %s" % (b["id"], " · ".join(n for n, w in bad if w == why), why)   # 두 끝의 사유가 같으면 한 번만
                    for why in dict.fromkeys(w for _n, w in bad if w)]
            if not team and remote and tip == b["tip"] and remote != tip and not git.is_ancestor(remote, tip):
                out.append("%s %s 의 로컬 끝을 읽었다. origin/%s 의 커밋이 거기 다 있다고 확인되지 않았다" % (b["id"], br, br))
    return out


def unread_later(git, blocks: list, epic: str, late: dict, main, rel: str) -> list:
    """epic(이 에픽)을 뺀 머지된 에픽 전부와 late(머지를 알아보지 못했을 수 있는 에픽)의 뒤 계획 브랜치를 찾는 길에서 읽지 못한 것의
    사유 — 그 브랜치는 자기 로드맵 사본에만 적혀 있고, 상태 계산(rs.extra_branches)은 읽지 못한 사본을 말없이 넘긴다. 그러면 의존도 겹침도
    없는 에픽은 「머지됨」 이 되어 이웃에서 빠지므로 이웃인지 보지 않는다. 상태 계산은 late 의 뒤 계획을 찾지 않아
    여기서 찾고, 남아 있는 브랜치를 낸다. squash 로 기본 브랜치에 들어간 것일 수 있어, 그 결정을 읽지 않았다고 하지는 않는다."""
    ids = [b["id"] for b in blocks if b["id"] != epic and b["stage"] == "머지됨" or b["id"] in late]
    told = len(git.failures)
    lost = [t[:8] for t in (git.unmerged_tips(main) if ids else []) if re.fullmatch("[0-9a-f]{40}|[0-9a-f]{64}", t)   # 서명 확인 줄이 섞인다
            and git.blob(t, rel) is None and _in_tree(git, t, rel) not in (False, "tree")]   # 그 경로가 없거나 폴더면 읽지 못한 것이 아니다
    why = ["로드맵 사본을 읽지 못한 브랜치 끝 %d곳 — %s" % (len(lost), " · ".join(lost[:3]))] if lost else git.failures[told:]
    out = ["%s 뒤 계획의 브랜치가 있는지 확인하지 못했다(%s)" % (" · ".join(ids), " · ".join(why))] if why else []
    later = rs.extra_branches(git, main, rel, [b for b in blocks if b["id"] in late])[0] if late else {}
    return out + ["%s 단계는 %s인데 %s에 문서가 있고, 뒤 계획의 브랜치 %s 이 남아 있다(그 결정까지 읽었는지 확인하지 못했다)"
                  % (b["id"], b["stage"], _where(_tree(b, main), main), br) for b in blocks for br in later.get(b["id"], [])
                  if any(bad or tip and not git.is_ancestor(tip, main)   # 지워진 것과 기본 브랜치에 다 들어간 것은 내지 않는다
                         for tip, bad in (_end(git, p + br) for p in ("refs/heads/", "refs/remotes/origin/")))]


def _bundle_docs(git, tree: str, bundle: str, specs_dir: str) -> list:
    """그 트리에서 묶음을 source_intent 로 드는 설계문서. 폴더의 문서를 하나라도 읽지 못하면 failures 에 남는다 —
    git grep 은 다른 문서가 맞으면 그때도 종료 코드 0 이고 표준 오류로만 알린다(rs.find_specs 는 그것을 보지 않는다)."""
    rc, out, err = git.run_err("grep", "-l", "-z", "-F", "-e", bundle, tree, "--", specs_dir)
    bad = _errors(err)
    if bad or rc not in (0, 1):
        git.fail("grep", rc, bad or err)   # 읽지 못한 문서가 여럿이면 git 이 대는 차례가 돌 때마다 다르다
    # 도중에 멈췄으면(손상된 객체) 앞서 나온 문서도 쓰지 않는다 — 상태 계산도 그때 비워 둬, 단계가 어긋난 것으로 읽힌다
    paths = [p[len(tree) + 1:] for p in out.split("\0") if p] if rc == 0 else []
    texts = {p: git.blob(tree, p) for p in paths}   # 읽지 못한 것은 남긴다 — 부르는 쪽이 사유로 낸다
    return [p for p, t in texts.items() if t is None or unquote(legacy_names.source_of(frontmatter(t))) == bundle]


def uncounted_neighbors(git, report: dict, main, near: set, roadmap: str, team: bool) -> tuple:
    """(상태 계산의 목록에 없는데 읽히는 문서 {에픽: [경로 …]}, 이웃의 설계문서를 찾는 길에서 난 실패들).
    near 는 이웃이거나 함께 진행 중일 수 있는 에픽이다(team 은 과제 파일을 읽어 본 이웃을 뺀다 — 결정이 거기에만 있다).
    b["specs"] 는 상태 계산이 읽지 못한 문서를 말없이 뺀 목록이라, 거기 없는 문서는 없다고 확인될 때만 넘어간다. 거기 있는 문서를
    읽지 못한 것은 neighbors 가 낸다. 다른 에픽이나 이 에픽 자신을 읽다가 난 실패는 넣지 않는다."""
    if report["handoffs"] is None:   # 상태 계산이 앞에서 멈췄다 — 의존 · 겹침이 비어 온다
        return {}, report["format_errors"]
    found = [b for b in report["blocks"] if b["id"] in near and b["kind"] != "decision"]
    if not found or main is None:
        return {}, ["%s %s" % (" · ".join(b["id"] for b in found), git.default_reason or rs.NO_DEFAULT)] if found else []
    git = git.without_links() if team else git
    parsed, late, why = {p["id"]: p for p in rs.parse_roadmap(_read(roadmap) or "")[1]}, {}, {}
    for b in found:
        told, got, fields = len(git.failures), [], parsed[b["id"]]["fields"]
        tree = _tree(b, main)   # 상태 계산은 머지를 못 보면(얕은 클론 · squash) 기본 브랜치를 보지 않는다
        design = b["job"]["intent"].rpartition("/")[0] + "/" + team_layout.DESIGN_FILE if team else fields.get("spec", "")
        docs = rs.field_list(fields.get("산출물", design))
        if not tree:   # 단계를 몰라 읽을 사본을 고르지 못했다. 브랜치 이름을 떼어 같은 사유를 한 번만 낸다
            states = [st["uncountable"][len(st["branch"]) + 2:] for st in b["branch_states"] if st.get("uncountable")]
            got, docs = ["단계 알 수 없음 — " + w for w in states or [b["reason"]]], []
        elif b["bundle"] and "산출물" not in fields and not docs:
            docs = _bundle_docs(git, tree, b["bundle"], report["settings"]["specs_dir"])
        for path in (p for p in docs if p not in b["specs"]):
            there = _in_tree(git, tree, path)
            if there is None:
                got.append("%s 있는지 확인하지 못했다(%s) — %s" % (_doc(fields)[1], git.failures.pop(), path))
            elif git.why(tree, path):   # 새 형식의 링크 — _in_tree 는 링크인 폴더 아래의 경로를 없다고 한다
                got.append("%s 읽지 못했다(%s) — %s" % (_doc(fields)[0], git.why(tree, path), path))
            elif there and there != "tree" and git.blob(tree, path) is None:
                got.append("%s 읽지 못했다 — %s" % (_doc(fields)[0], path))
            elif there:
                late.setdefault(b["id"], []).append(path)
        for w in dict.fromkeys(got + ["git 읽기 실패 — " + f for f in git.failures[told:]]):
            why.setdefault(w, []).append(b["id"])
    return late, ["%s %s" % (" · ".join(ids), w) for w, ids in why.items()]


def _late_note(b: dict, main) -> str:
    """상태 계산이 세지 않은 문서를 읽은 줄의 꼬리 — 아직 시작하지 않은 에픽이 고칠 파일을 적은 것인지, 머지를 알아보지 못한
    에픽(얕은 클론 · squash)인지 git 으로는 가르지 못한다."""
    return " — 단계는 %s인데 %s에 %s 있다(끝난 에픽인지 확인하지 못했다)" % (
        b["stage"], _where(_tree(b, main), main), _doc(b["extras"])[1])


def neighbors(bundle: str, root: str) -> list:
    bpath = _resolve(bundle, root)
    btext = _read(bpath)
    if btext is None:
        return ["[spec-distill] 로드맵 속 위치를 보일 수 없다 — 묶음을 읽지 못했다: %s" % bundle]
    fm = frontmatter(btext)
    kind = unquote(fm.get("type", ""))
    if kind not in ("epic-bundle", JOB_KIND):
        return []
    epic = unquote(fm.get("job" if kind == JOB_KIND else "epic", ""))
    if kind == JOB_KIND:
        try:
            rel = team_files.roadmap_rel({k: unquote(v) for k, v in fm.items()})
        except FormatError as exc:   # 레포 밖을 가리키는 로드맵은 열지 않는다
            return ["[spec-distill] 로드맵 속 위치를 보일 수 없다 — %s" % exc]
    else:
        rel = unquote(fm.get("roadmap", ""))
    git = rs.Git(root)
    report = rs.build(git, argparse.Namespace(roadmap=None, roadmap_file=os.path.join(root, rel), json=True))
    blocks = {b["id"]: b for b in report["blocks"]}
    problems = report["format_errors"] + report["unknown_reasons"]
    if epic not in blocks:
        return ["[spec-distill] 로드맵 속 위치를 보일 수 없다 — %s" % " · ".join(problems)] if problems else []
    me = blocks[epic]
    deps = [d for d in me["deps"] if d in blocks]
    dependents = [b["id"] for b in report["blocks"] if epic in b["deps"]]
    out = ["로드맵 속 위치 — %s" % rel, "  " + _line(me)]
    out += ["  의존: " + _line(blocks[d]) for d in deps]
    out += ["  이 에픽에 의존: " + _line(blocks[d]) for d in dependents]
    together = [p["id"] for p in (me.get("parallel") or []) if p["id"] in blocks and blocks[p["id"]]["specs"]]
    out += ["  함께 진행 중: " + _line(blocks[t]) for t in together]
    if problems:
        out.append("  로드맵 상태 검사 불가 %d개 — 위 단계가 틀릴 수 있다: %s" % (len(problems), " · ".join(problems)))
    overlap = {x for o in report["overlaps"] if epic in o["blocks"] for x in o["blocks"] if x != epic}
    near = set(deps) | set(dependents) | overlap | set(together)
    main, _name = git.default_branch()
    try:
        team = team_layout.layout_of(frontmatter(_read(os.path.join(root, rel)) or "")) == team_layout.LAYOUT_TEAM
    except team_layout.UnknownLayout as exc:   # 모르는 형식은 옛 형식 규칙으로 읽지 않는다
        return out + ["이웃 에픽의 결정 — 셀 수 없음: %s" % cbc.unknown_layout(rel, exc.value)]

    maybe = near | {p["id"] for p in me.get("parallel") or []}
    seen = {b["id"] for b in report["blocks"] if team and b["id"] in near and _tree(b, main)}   # 과제 파일을 읽어 본다
    late, lost = uncounted_neighbors(git, report, main, maybe - seen, os.path.join(root, rel), team)
    lost = (unread_tips(git, report["blocks"], maybe, team)
            + unread_later(git, report["blocks"], epic, late, main, report["roadmap"]) + lost)

    def head(dec, unread, none):   # 결정을 찾았어도 읽지 못했거나 세지 못한 이웃이 있으면 그것을 댄다
        why = unread + lost
        return "이웃 에픽의 결정" + (" — 셀 수 없음: " + " · ".join(why) if why else "" if dec else
                               " — 결정 줄이 있는 이웃 에픽 없음" if late else " — " + none)   # 문서는 있었다
    if team:
        dec, unread = _team_decisions(git.without_links(), main, report["blocks"], near, late)
        return out + [head(dec, unread, "과제 폴더가 있는 이웃 에픽 없음")] + dec
    dec, unread = [], []   # 보일 줄 · 읽지 못한 이웃의 사유
    for b in report["blocks"]:
        tree, extra = _tree(b, main), late.get(b["id"], [])
        for spec in (b["specs"] if b["id"] in near else []) + extra:
            note = _late_note(b, main) if spec in extra else ""
            text = git.blob(tree, spec) if tree else None
            if tree and text is None and _in_tree(git, tree, spec) == "tree":   # 읽지 못한 것이 아니라 결정 기록이 있을 파일이 아니다
                dec.append("  %s — %s 폴더라 결정을 찾아보지 않았다 — %s" % (b["id"], _doc(b["extras"])[1], spec))
                continue
            if text is None:
                what = _doc(b["extras"])[0]
                dec.append("  %s — %s 읽지 못했다: %s" % (b["id"], what, spec))
                unread += ["%s %s 읽지 못했다 — %s" % (b["id"], what, spec)] if tree else []
                continue
            try:
                body = section_body(text, "## 결정 기록") or ""
            except FormatError as exc:   # 못 읽은 절은 「결정 줄 없음」(0)이 아니라 셀 수 없음이다
                why = "결정 기록 절을 읽지 못했다(%s) — %s" % (exc, spec)
                dec.append("  %s — 셀 수 없음: %s" % (b["id"], why))
                unread.append("%s %s" % (b["id"], why))
                continue
            lines = [l for l in body.splitlines() if DECISION_LINE_RE.match(l)]
            if lines:
                dec.append("  %s — %s%s" % (b["id"], spec, note))
                dec += ["    " + l for l in lines]
            elif b["id"] in near:   # 함께 갈 수 있기만 한 에픽은 결정 줄이 있을 때만 보인다
                dec.append("  %s — 결정 줄 없음 — %s%s" % (b["id"], spec, note))
    return out + [head(dec, unread, "설계문서가 있는 이웃 에픽 없음")] + dec


def _team_decisions(git, main, blocks: list, near: set, late=()) -> tuple:
    """team 이웃(과제 폴더가 있는 블록)마다 그 트리의 INTENT.md 결정 기록 줄. 없음 · 못 읽음 · 칸 깨짐은 「셀 수 없음」 이다.
    late 는 함께 갈 수 있기만 한데 상태 계산이 세지 않은 문서가 있는 에픽이다 — 결정 줄이 있을 때만 보인다.
    (보일 줄, 읽지 못한 이웃의 사유). 읽을 트리가 없는 이웃의 사유는 uncounted_neighbors 가 낸다(기본 브랜치나 단계를 모른다)."""
    dec, unread = [], []
    for b in blocks:
        job = b.get("job") or {}
        path = job.get("intent")
        if not path or b["id"] not in near and b["id"] not in late:
            continue
        tree, why, lines = _tree(b, main), None, []
        text = git.blob(tree, path) if tree else None
        if main and not tree:
            why = "단계를 알 수 없어 어느 사본의 결정이 지금 것인지 모른다"
        elif text is None:
            link = git.why(tree, path) if tree else ""   # _in_tree 는 링크를 따라가지 않아 링크인 폴더 아래의 경로를 없다고 한다
            why = ("과제 파일을 읽지 못했다(%s)" % link if link else
                   _where(tree, main) + "에 과제 파일이 없다" if tree and _in_tree(git, tree, path) is False
                   else "과제 파일을 읽지 못했다")
        else:
            try:
                lines = team_files.decision_lines(text)
            except FormatError as exc:
                why = "결정 기록 칸을 읽지 못했다(%s)" % exc
        if why:
            dec.append("  %s — 셀 수 없음: %s — %s" % (b["id"], why, path))
            unread += ["%s %s — %s" % (b["id"], why, path)] if tree else []
            continue
        if lines:
            dec.append("  %s — %s%s" % (b["id"], path, _late_note(b, main) if b["id"] in late else ""))
            dec += ["    " + l for l in lines]
        elif b["id"] in near:
            dec.append("  %s — 결정 줄 없음 — %s" % (b["id"], path))
    return dec, unread


def rejected(spec: str, root: str) -> list:
    """설계문서 `## 번호 대조` 표의 「기각」 행 — 번호 수와 줄마다 번호 · 이유. 표 절이 없으면 빈 목록."""
    text = _read(_resolve(spec, root))
    if text is None:
        return ["%s — 셀 수 없음: 설계문서를 읽지 못했다(%s)" % (REJECTED_HEAD, spec)]
    try:
        if section_body(text, cbc.TABLE_HEADING) is None:
            return []
        rows = [(ids, cell) for ids, verb, cell in cbc.table_rows(text) if verb.startswith("기각")]
    except FormatError as exc:
        return ["%s — 셀 수 없음: %s" % (REJECTED_HEAD, exc)]
    n = sum(len(ids) for ids, _cell in rows)
    if not n:
        return ["%s 없음" % REJECTED_HEAD]
    head = ("%s %d개 — 반영으로 되돌릴 번호가 있으면 「수정 필요」를 고르고 이어지는 질문의 기타 칸에 그 번호를 적는다."
            % (REJECTED_HEAD, n))
    return [head] + ["- %s — %s" % (" · ".join(ids), cell) for ids, cell in rows]


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="spec_review_bundle.py",
                                 description="spec-review --bundle: 정답 출처 확인 · 진입 대조 · 로드맵 위치와 이웃 결정 · 기각 번호.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("entry")
    e.add_argument("--spec", required=True)
    e.add_argument("--bundle", default="")
    e.add_argument("--root", required=True)
    n = sub.add_parser("neighbors")
    n.add_argument("--bundle", required=True)
    n.add_argument("--root", required=True)
    r = sub.add_parser("rejected")
    r.add_argument("--spec", required=True)
    r.add_argument("--root", required=True)
    args = ap.parse_args(argv)
    try:
        if args.cmd == "entry":
            lines = entry(args.spec, args.bundle, args.root)
        elif args.cmd == "rejected":
            lines = rejected(args.spec, args.root)
        else:
            lines = neighbors(args.bundle, args.root)
    except Exception as exc:  # 확인이 죽어도 조용히 통과로 내지 않는다 — 사유를 줄로 낸다
        if args.cmd == "entry":
            lines = ["[spec-distill] 번호 대조 진입 검사 내부 오류 — %s: %s. --bundle 확인과 번호 대조 없이 리뷰한다."
                     % (type(exc).__name__, exc), "질문 줄: 번호 대조 경고 1개: 검사 불가", "번호 대조 경고 1개",
                     "bundle-entry: PROCEED -"]
        elif args.cmd == "rejected":
            lines = ["%s — 셀 수 없음: 내부 오류 %s: %s" % (REJECTED_HEAD, type(exc).__name__, exc)]
        else:
            lines = ["[spec-distill] 로드맵 속 위치를 보일 수 없다 — 내부 오류 %s: %s" % (type(exc).__name__, exc)]
    if lines:
        print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
