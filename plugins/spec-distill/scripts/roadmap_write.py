#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""roadmap_write.py — 승인된 분해안 표로 로드맵 · 에픽 묶음을 쓰고, 쓴 직후 검증한다.

명령줄:
  roadmap_write.py create --brief <brief> --audit <audit> --plan-table <표 파일> --out <로드맵 폴더>
                          --title <제목> --date <YYYY-MM-DD> --approval <승인 원문> [--layout team]
                          (--layout team 이면 팀 폴더 전체를 한 거래로 만들고 쓴 뒤 team 나무 검사까지 돈다.
                          역할 이름의 --out 은 형식과 무관하게 거절한다)
  roadmap_write.py update --roadmap <로드맵> --brief <brief> --audit <audit> --plan-table <새 표 파일>
                          --date <YYYY-MM-DD> --change <사유 한 줄> --approval <사용자 말 그대로>
                          (--approval 은 create · update 에서 여러 번 줄 수 있다. team 형식이면 있던 과제의 INTENT.md 는
                          다시 쓰지 않고, 목표 · 범위 · 지시 원문 범위가 바뀐 과제는 손으로 고칠 글을 낸다)
  roadmap_write.py extract --roadmap <로드맵>     로드맵 블록 · 묶음에서 분해안 표를 뽑아 낸다(쓰지 않는다)
  roadmap_write.py migrate --roadmap <로드맵>     로드맵 블록을 새 형식으로 다시 쓴다(재분해 이력은 그대로)
  roadmap_write.py original --brief <brief> --out <로드맵 폴더> [--framing-audit <경로>]
                          team 형식의 원자료 사본(original.md)을 만들거나 끝에 덧붙인다(분해안을 쓰기 전에 부른다).
                          audit 은 brief 경로의 `.md` 를 `.audit.md` 로 바꾼 파일이다
  roadmap_write.py common-docs --roadmap <로드맵> --base <ref> [--for-commit]
                          team 형식이면 로드맵 폴더 바로 아래의 공통 문서 셋 가운데 작업 트리에 있고 <ref> 에 없는 것을
                          레포 상대 경로로 한 줄씩 낸다(옛 형식이면 아무 줄도 없다). --for-commit 이면 생성기가 만든 파일이
                          모두 있고 git 이 무시하지 않는지도 본다. 읽기만 한다
  roadmap_write.py job new --roadmap <team 로드맵> --name <이름> --branch <브랜치> --paths <쉼표 목록> --goal <한 줄>
                          [--not <한 줄>]…   단순 작업(kind: task)의 과제 폴더를 만든다 — 지시 원문은 표준 입력의
                          바이트 그대로다. 브랜치를 만들거나 커밋하지 않는다
  roadmap_write.py job sync --result <결과 파일 경로> [--role <역할> --bundle-at <커밋> --job-at <커밋>] [--rules-at <커밋>]
                          [--ledger <원장> --plan-file <계획>] [--end <커밋>]   결과 파일을 맞춘다 — 없으면 머리를 만들고,
                          원장의 끝난 Task · Ruling 줄 가운데 없는 것만 덧붙이고, --end 면 끝 줄을 단다.
                          끝 줄이 없는 결과 파일(이어 쓰는 파일)에 --bundle-at · --job-at 을 함께 주면 머리의 두 커밋을 고친다
                          (둘 가운데 하나만 주면 사용법 오류). --rules-at(팀 규칙을 읽은 상태 브랜치 커밋)은 그 둘과
                          함께만 주고 머리의 bundle_at 바로 뒤에 적는다(이어 쓰는 파일에 둘만 주면 옛 rules_at 줄을 지운다).
                          끝 줄이 있는 파일은 고치지 않는다.
                          git 은 레포 뿌리 · 레포 설정을 읽을 때만 부른다

종료 코드: 0 성공 · 1 쓰지 않음(표 오류 · 덮어쓰기 거부 · 검증 실패 — 쓴 것은 모두 되돌렸다) · 2 사용법 오류 ·
          3 읽지 못했거나 커밋할 파일이 모자라다(common-docs — 까닭은 표준 오류에) ·
          4 사람이 손으로 고칠 것이 남았다(update · team 형식 — 손으로 고칠 INTENT.md 를 화면에 냈다. 다른 바뀜은 썼고,
          지시 원문 범위만 다르면 아무것도 쓰지 않았다).

검증은 쓴 로드맵에 `roadmap_status.py --roadmap-file <로드맵> --json` 을 돌려 format_errors · unassigned ·
orphans · unknown_ids 넷이 모두 빈 목록일 때만 성공이다. 검사기의 종료 코드는 보지 않는다 — 기본 브랜치(origin/HEAD)를
못 읽으면 3, 진행 경고면 1 이 나와 생성물의 유효성과 무관하다.
create 는 표 파일의 `## 생성 기록` 절에 자기가 만든 파일을 적고, 다시 돌 때 그 기록에 있는 파일만 덮어쓴다.
"""
from __future__ import annotations

import argparse
import contextlib
import dataclasses
import errno
import json
import os
import re
import secrets
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import roadmap_render as R  # noqa: E402
import team_check  # noqa: E402
import team_layout  # noqa: E402
import team_write  # noqa: E402
from roadmap_model import (  # noqa: E402
    DATE_RE, FormatError, brief_risk_numbers, brief_section, brief_universe, frontmatter, id_sort_key, parse_roadmap,
    quotes, section_body, strip_quotes, unquote)

RS = Path(__file__).resolve().parent / "roadmap_status.py"
EXIT_TODO = 4   # 사람이 손으로 고칠 것이 남았다 — 쓴 뒤일 수도, 아무것도 쓰지 않았을 수도 있다
RECORD_HEADING = "## 생성 기록"
LISTS = ("format_errors", "unassigned", "orphans", "unknown_ids")
RISK_ORDER_NOTICE = ("[spec-distill] 위험 줄에 번호가 없어 줄 순서로 매겼다(brief §5 · K 번호) — "
                     "위험 줄을 지우거나 옮긴 뒤 다시 만들면 번호가 다른 위험에 붙는다. "
                     "위험 줄마다 번호를 박고(`- 위험 K<n> — …`) "
                     "다시 만들면 번호가 그 줄에 붙어 다닌다.")
RANGES_ONLY = ("[spec-distill] 아무것도 쓰지 않았다 — 표와 로드맵은 같고, 지시 원문 범위만 과제의 INTENT.md 와 다르다. "
               "범위는 INTENT.md 에만 있으니 아래대로 손으로 고친다")
NO_RANGE = "%s: 지시 원문에 줄 범위가 없다 — 표의 그 행을 만들 수 없다"


class Refused(Exception):
    """쓰지 않는다 — 사유를 그대로 보이고 rc 1."""


class Usage(Exception):
    """사용법 오류 — rc 2."""


# ── 경로 · 읽기 ──────────────────────────────────────────────────────────────

def git_top(path) -> Path:
    d = Path(os.path.realpath(str(path)))
    while not d.is_dir():
        d = d.parent
    proc = subprocess.run(["git", "-C", str(d), "rev-parse", "--show-toplevel"],
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    if proc.returncode != 0:
        raise Usage("git 작업 트리 밖이다: %s" % path)
    return Path(os.path.realpath(proc.stdout.decode("utf-8").strip()))


def rel(top: Path, path) -> str:
    try:
        return Path(os.path.realpath(str(path))).relative_to(top).as_posix()
    except ValueError:
        raise Usage("%s 가 작업 트리 %s 밖이다" % (path, top))


def read(path, keep_newlines: bool = False) -> str:
    """UTF-8 글. keep_newlines 면 줄바꿈을 바꾸지 않고 바이트 그대로(CRLF 가 LF 로 접히지 않는다)."""
    try:
        if keep_newlines:
            return Path(path).read_bytes().decode("utf-8")
        return Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise Refused("못 읽었다: %s (%s)" % (path, exc))


# ── 쓰기 트랜잭션 ────────────────────────────────────────────────────────────

UNMADE = "unmade"   # 기록의 줄 종류 — 적어 두었으나 만들지 못한 자리


def _atomic(path: Path, data: bytes, making=lambda path: contextlib.nullcontext(), new: bool = False):
    """making(경로) 은 새 파일을 만드는 일을 감싼다(Txn.making) — 임시 파일, 그리고 new 면 path 자신."""
    tmp = str(path.parent / (".roadmap_write." + secrets.token_hex(8)))
    with making(tmp):
        fd = os.open(tmp, os.O_RDWR | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        view, done = memoryview(data), 0
        while done < len(data):   # 짧은 쓰기를 다 쓴 것으로 바꿔 놓지 않는다 — 받는 만큼 이어 쓰고, 더 못 받으면 실패다
            n = os.write(fd, view[done:])
            if n <= 0:
                raise OSError(errno.ENOSPC, "짧은 쓰기 — %d/%d 바이트만 썼다" % (done, len(data)), str(path))
            done += n
        os.fsync(fd)
        os.close(fd)
        if path.exists():
            mode = path.stat().st_mode & 0o777
        else:
            mask = os.umask(0)
            os.umask(mask)
            mode = 0o666 & ~mask
        os.chmod(tmp, mode)
        with making(path) if new else contextlib.nullcontext():
            os.replace(tmp, str(path))
    except BaseException:
        try:
            os.close(fd)
        except OSError:
            pass
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


class Txn:
    """쓴 것을 기억했다가 되돌린다 — 덮어쓴 파일은 원래 바이트로, 새 파일 · 새 폴더는 지운다. journal 을 주면 새로 만드는 자리(임시 파일도)를
    만들기 전에 그 파일에도 적는다 — 이 프로세스가 되돌리지 못하고 어디서 죽어도 부른 쪽이 무엇을 만들었는지 안다."""

    def __init__(self, journal=None):
        self.saved, self.created, self.dirs, self.journal = {}, [], [], journal

    def _note(self, kind: str, path):
        if self.journal:
            with open(self.journal, "a", encoding="utf-8") as f:   # 줄바꿈이 앞에 온다 — 쓰다 만 앞 줄에 붙지 않는다
                f.write("\n" + json.dumps([kind, str(path)]))

    @contextlib.contextmanager
    def making(self, path, kind: str = "file"):
        """먼저 적고 만든다. 만들지 못했으면 그 이름의 것은 남의 것일 수 있어 적은 것을 물린다."""
        self._note(kind, path)
        try:
            yield
        except BaseException:
            with contextlib.suppress(OSError):   # 물리지 못해도 만들지 못한 까닭을 낸다
                self._note(UNMADE, path)
            raise

    def ensure_dir(self, d: Path):
        missing = []
        while not d.exists():
            missing.append(d)
            d = d.parent
        for m in reversed(missing):
            with self.making(m, "dir"):
                m.mkdir()
            self.dirs.append(m)

    def _remember(self, path: Path) -> bool:
        """처음 보는 새 파일이면 참."""
        if path in self.saved or path in self.created:
            return False
        if path.exists():
            self.saved[path] = path.read_bytes()
            return False
        self.created.append(path)
        return True

    def write(self, path: Path, text: str):
        new = self._remember(path)
        _atomic(path, text.encode("utf-8"), self.making, new)

    def remove(self, path: Path):
        self._remember(path)
        path.unlink()

    def rollback(self) -> list:
        errs = []
        for path, data in self.saved.items():
            try:
                _atomic(path, data)
            except OSError as exc:
                errs.append("%s 를 원래 바이트로 되돌리지 못했다: %s" % (path, exc))
        for path in self.created:
            try:
                if path.exists():
                    path.unlink()
            except OSError as exc:
                errs.append("%s 를 지우지 못했다: %s" % (path, exc))
        for d in reversed(self.dirs):
            try:
                d.rmdir()
            except OSError as exc:
                errs.append("%s 폴더를 지우지 못했다: %s" % (d, exc))
        return errs


def run_txn(txn: Txn, body):
    """body() 가 실패하면 되돌리고, 되돌리지 못한 것이 있으면 사유에 붙여 다시 올린다."""
    try:
        body()
    except BaseException as exc:
        errs = txn.rollback()
        if errs:
            raise Refused("%s / 되돌리지 못했다: %s" % (exc, " · ".join(errs)))
        raise


# ── 검증 ─────────────────────────────────────────────────────────────────────

def judge(stdout: str, rc: int) -> list:
    """검사기 JSON 에서 실패 사유 목록. 빈 목록이면 통과. rc 는 사유 글에만 쓴다."""
    try:
        report = json.loads(stdout)
    except ValueError:
        report = None
    if not isinstance(report, dict):
        return ["검사기 출력을 읽지 못했다(rc %d)" % rc]
    reasons = []
    for key in LISTS:
        value = report.get(key)
        if not isinstance(value, list):
            why = " · ".join(str(x) for x in report.get("unknown_reasons") or []) or "값 없음"
            reasons.append("%s: 셀 수 없음 — %s" % (key, why))
        elif value:
            reasons.append("%s: %s" % (key, " · ".join(str(x) for x in value)))
    return reasons


def _status_json(top: Path, roadmap: Path):
    try:
        proc = subprocess.run([sys.executable, str(RS), "--roadmap-file", str(roadmap), "--json"],
                              cwd=str(top), stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except OSError as exc:
        return "", -1, str(exc)
    return proc.stdout.decode("utf-8", "replace"), proc.returncode, ""


def validate(top: Path, roadmap: Path) -> list:
    out, rc, err = _status_json(top, roadmap)
    if err:
        return ["검사기를 돌리지 못했다: %s" % err]
    return judge(out, rc)


# ── 생성 기록 ────────────────────────────────────────────────────────────────

def read_record(text: str) -> set:
    try:
        body = section_body(text, RECORD_HEADING)
    except FormatError as exc:
        raise Refused(str(exc))
    return {l[2:].strip() for l in (body or "").splitlines() if l.startswith("- ")}


def with_record(text: str, paths) -> str:
    block = RECORD_HEADING + "\n\n" + "".join("- %s\n" % p for p in sorted(paths))
    lines = text.splitlines(keepends=True)
    start = next((i for i, l in enumerate(lines) if l.rstrip("\r\n") == RECORD_HEADING), None)
    if start is None:
        return text.rstrip("\n") + "\n\n" + block
    end = next((j for j in range(start + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
    tail = "".join(lines[end:])
    return "".join(lines[:start]) + block + ("\n" + tail if tail else "")


# ── 명령 ─────────────────────────────────────────────────────────────────────

def _date(value: str) -> str:
    if not DATE_RE.fullmatch(value):
        raise Usage("--date 는 YYYY-MM-DD 다: %r" % value)
    return value


def roadmap_layout(text: str):
    """로드맵 머리말의 형식(옛 형식이면 None). 모르는 값이면 Refused — 옛 형식 규칙으로 읽지 않는다."""
    try:
        return team_layout.layout_of(frontmatter(text))
    except team_layout.UnknownLayout as exc:
        raise Refused("모르는 형식이라 읽지 않는다 — 로드맵 머리말 %s: %s (아는 값: %s)"
                      % (team_layout.LAYOUT_KEY, exc.value, " · ".join(team_layout.LAYOUTS)))


def _check_team_tree(top: Path, team, base=None) -> list:
    """거래 안에서 — team 나무 검사의 오류 · 검사 불가가 있으면 Refused(되돌린다). 통과하면 알림 줄을 화면에 낼 꼴로 돌려준다."""
    errors, unknown, notes = team_check.check_tree(top, team, base)
    if errors or unknown:
        raise Refused("team 나무 검사 실패 — %s" % " / ".join(errors + ["검사 불가 — " + u for u in unknown]))
    return team_write.check_screen([], notes)


def cmd_create(a) -> int:
    out_dir = Path(os.path.realpath(a.out))
    problem = team_layout.team_name_problem(out_dir.name)
    if problem:   # 형식과 무관하게 — 역할 폴더와 로드맵 폴더가 같은 자리에 산다
        raise Refused(problem)
    top = git_top(out_dir)
    W = sys.modules[__name__]
    team = team_write.team_for(top, out_dir, W) if a.layout else None
    base = team_write.base_arg(a.base, W)
    roadmap = out_dir / "roadmap.md"
    brief_rel, audit_rel, roadmap_rel = rel(top, a.brief), rel(top, a.audit), rel(top, roadmap)
    _audit_path_check(a.brief, a.audit)
    date = _date(a.date)
    table_path = Path(a.plan_table)
    table_text = read(table_path)
    rows = R.parse_table(table_text, a.layout)
    idx = R.index_brief(read(a.brief), read(a.audit))
    history = R.history_entry(date, "처음 로드맵", [], a.approval).rstrip("\n")
    once, said = {}, []   # 없을 때만 까는 파일 · 화면 줄(team) — 생성 기록에 적지 않는다
    if team:
        files, once, said = team_write.create_files(top, team, rows, idx, a.title, brief_rel, roadmap_rel, history,
                                              Path(a.brief), W)
    else:
        files = {roadmap: R.render_roadmap(read(R.TEMPLATE), rows, idx, a.title, brief_rel, roadmap_rel, history)}
        for r in rows:
            if r.kind == R.KIND_BUNDLE:
                files[out_dir / (r.id + ".md")] = R.render_bundle(r, idx, roadmap_rel, brief_rel, audit_rel)
    record = read_record(table_text)
    targets = {rel(top, p) for p in files}
    present = (lambda p: os.path.lexists(str(p))) if team else (lambda p: p.exists())   # team: 매달린 링크도 남의 파일이다
    stray = sorted(rel(top, p) for p in files if present(p) and rel(top, p) not in record)
    if stray:
        raise Refused("이 생성기가 만들지 않은 파일은 덮어쓰지 않는다 — %s" % " · ".join(stray))
    if team:
        team_write.check_rerun(top, team, record, files, W)
    stale = [] if team else [top / p for p in sorted(record - targets) if (top / p).parent == out_dir]
    txn = Txn(a.journal)
    screen, checked = [], []   # 화면 줄은 거래 안에서 계산한다 — 커밋 뒤에는 예외가 날 일을 하지 않는다

    def body():
        txn.ensure_dir(out_dir)
        for path, text in list(files.items()) + list(once.items()):
            txn.ensure_dir(path.parent)
            txn.write(path, text)
        for path in stale:
            if path.exists():
                txn.remove(path)
        reasons = validate(top, roadmap)
        if reasons:
            raise Refused("검증 실패 — %s" % " / ".join(reasons))
        if team:
            checked.extend(_check_team_tree(top, team, base))
            screen.extend(team_write.range_screen(top, team, rows))
        txn.write(table_path, with_record(table_text, targets))

    run_txn(txn, body)
    if team:
        print("[spec-distill] 팀 폴더를 만들었다: %s (과제 %d개 · 없어서 깐 파일 %d개) — 검사기 네 목록이 비었고 team 나무 검사를 통과했다"
              % (team.dir, sum(1 for r in rows if r.kind == R.KIND_BUNDLE), len(once)))
        for line in said + checked + screen:
            print(line)
    else:
        print("[spec-distill] 로드맵을 만들었다: %s (묶음 %d개) — 검사기 네 목록이 비었다"
              % (roadmap_rel, len(files) - 1))
    if idx.k_by_order:
        print(RISK_ORDER_NOTICE)
    return 0


def cmd_extract(a) -> int:
    roadmap = Path(os.path.realpath(a.roadmap))
    rdir = roadmap.parent
    text = read(roadmap)
    layout = roadmap_layout(text)
    rows = R.extract_rows(text, lambda name: read(rdir / name) if (rdir / name).is_file() else None)
    if layout == team_layout.LAYOUT_TEAM:   # 범위 칸이 「없음」 인 묶음 행은 표가 받지 않는다 — 틀린 표 대신 그 INTENT.md 를 짚는다
        missing = [os.path.join(os.path.dirname(a.roadmap), team_layout.intent_rel(r.id))
                   for r in rows if r.kind == R.KIND_BUNDLE and not r.ranges]
        if missing:
            raise Refused(" / ".join(NO_RANGE % p for p in missing))
    sys.stdout.write(R.format_table(rows, layout))
    return 0


DONE = ("머지됨", "끝남")
NEW_ID_RE = re.compile(r"[A-Z][0-9]+")
ID_TOKEN_RE = re.compile(r"(?<![A-Za-z0-9])([A-Z])([0-9]+)")


def stages(top: Path, roadmap: Path) -> dict:
    """블록 번호 → 단계(옛 형식 · team 형식 모두 상태 계산이 센다). 머지 여부를 모르면 Refused."""
    out, rc, err = _status_json(top, roadmap)
    try:
        report = json.loads(out) if not err else None
    except ValueError:
        report = None
    if not isinstance(report, dict):
        raise Refused("머지 여부를 알 수 없다 — 검사기 출력을 읽지 못했다(rc %d) %s" % (rc, err))
    got = {b.get("id"): b.get("stage") for b in report.get("blocks") or []}
    unknown = sorted(i for i, s in got.items() if s in (None, "알 수 없음"))
    if not got or unknown:
        why = report.get("unknown_reasons") or report.get("format_errors") or unknown or ["블록 없음"]
        raise Refused("머지 여부를 알 수 없다 — %s" % " · ".join(str(x) for x in why))
    return got


def used_numbers(roadmap_text: str) -> dict:
    """글자마다 로드맵 블록 번호 · 재분해 이력에 나온 가장 큰 숫자. 이력의 「…」 는 사용자 말이라 세지 않는다."""
    history = strip_quotes(section_body(roadmap_text, "## 재분해 이력") or "")
    corpus = " ".join(R.epic_block_texts(roadmap_text)) + "\n" + history
    best = {}
    for letter, num in ID_TOKEN_RE.findall(corpus):
        best[letter] = max(best.get(letter, -1), int(num))
    return best


def _canonical(row, team=False):
    """표 행을 로드맵이 되읽히는 번호 순서로 맞춘 사본 — 묶음은 id 정렬, 그 밖은 발화(S) 먼저. 순서만 다른 표를 바뀜으로 세지 않는다.
    team 이면 지시 원문 범위를 뺀다 — 범위의 집은 INTENT.md 라 범위만 다른 행은 생성기가 쓸 것이 없다(손으로 고칠 것이다)."""
    if row.kind == R.KIND_BUNDLE:
        ids = sorted(set(row.ids), key=id_sort_key)
    else:
        ids = [t for t in row.ids if R._is_s(t)] + [t for t in row.ids if not R._is_s(t)]
    if team:
        return dataclasses.replace(row, ids=ids, ranges=[])
    return dataclasses.replace(row, ids=ids)


def _audit_path_check(brief, audit):
    """--audit 은 brief 경로의 `.md` 를 `.audit.md` 로 바꾼 파일이어야 한다(roadmap_status 가 그렇게 찾는다)."""
    b = os.path.realpath(str(brief))
    if not b.endswith(".md") or os.path.realpath(str(audit)) != b[:-3] + ".audit.md":
        raise Usage("--audit 은 --brief 경로의 `.md` 를 `.audit.md` 로 바꾼 파일이어야 한다")


def cmd_update(a) -> int:
    roadmap = Path(os.path.realpath(a.roadmap))
    top = git_top(roadmap)
    rdir = roadmap.parent
    roadmap_rel, brief_rel, audit_rel = rel(top, roadmap), rel(top, a.brief), rel(top, a.audit)
    _audit_path_check(a.brief, a.audit)
    date = _date(a.date)
    old_text = read(roadmap)
    if unquote(frontmatter(old_text).get("source_brief", "")) != brief_rel:
        raise Refused("로드맵의 source_brief 가 --brief(%s) 와 다르다" % brief_rel)
    layout = roadmap_layout(old_text)
    W = sys.modules[__name__]
    team = team_write.team_for(top, rdir, W) if layout else None
    base = team_write.base_arg(a.base, W)
    old_rows = R.extract_rows(old_text, lambda n: read(rdir / n) if (rdir / n).is_file() else None)
    new_rows = R.parse_table(read(a.plan_table), layout)
    idx = R.index_brief(read(a.brief), read(a.audit))
    old = {r.id: r for r in old_rows}
    new = {r.id: r for r in new_rows}
    changed = [i for i in new if i in old and _canonical(new[i], team) != _canonical(old[i], team)]
    added = [i for i in new if i not in old]
    removed = [i for i in old if i not in new]
    fix_ids, todo = team_write.hand_fixes(top, team, old, new, W) if team else ([], [])   # 손으로 고칠 과제 — 범위만 다른 행도
    unchanged = not (changed or added or removed) and list(new) == list(old)
    if unchanged and not fix_ids:
        print("[spec-distill] 바뀐 에픽이 없다 — 쓰지 않았다")
        return 0
    st = stages(top, roadmap)
    frozen = [i for i in changed + removed + [j for j in fix_ids if j not in changed] if st.get(i) in DONE]
    if frozen:
        raise Refused("머지되거나 끝난 에픽은 바꾸거나 지우지 않는다 — %s" % " · ".join(frozen))
    if unchanged:   # 범위만 다른 과제 — 쓰지 않고 고칠 글만
        print(RANGES_ONLY)
        for line in todo:
            print(line)
        return EXIT_TODO
    used = used_numbers(old_text)
    bad = [i for i in added if not NEW_ID_RE.fullmatch(i) or i != i[0] + str(int(i[1:]))]
    want = []
    for letter in sorted({i[0] for i in added if i not in bad}):
        got = sorted(int(i[1:]) for i in added if i[0] == letter and i not in bad)
        first = used[letter] + 1 if letter in used else 1
        expect = list(range(first, first + len(got)))
        if got != expect:
            want.append(" · ".join("%s%d" % (letter, n) for n in expect))
    if bad or want:
        raise Refused("새 에픽은 쓴 적 없는 다음 번호로 빈틈없이 이어 붙인다(`<대문자><숫자>`, 가장 큰 수 + 1 부터) — %s%s" % (
            "맞지 않는 번호 %s" % " · ".join(bad) if bad else "",
            "%s다음 번호 %s" % (" / " if bad else "", " / ".join(want)) if want else ""))
    foreign = [] if team else [rel(top, rdir / (i + ".md")) for i in added + changed
                               if new[i].kind == R.KIND_BUNDLE and (i not in old or old[i].kind != R.KIND_BUNDLE)
                               and (rdir / (i + ".md")).exists()]
    if foreign:
        raise Refused("이 생성기가 만들지 않은 파일은 덮어쓰지 않는다 — %s" % " · ".join(foreign))
    texts = R.epic_block_texts(old_text)
    blocks = [texts[r.id] if r.id in old and r.id not in changed else R.render_block(r, layout) for r in new_rows]
    changes = ["%s %s" % (label, " · ".join(ids))
               for label, ids in (("바뀐 에픽", changed), ("새 에픽", added), ("사라진 에픽", removed)) if ids]
    entry = R.history_entry(date, a.change, changes or ["순서만"], a.approval)
    new_text = R.append_history(R.replace_epics(old_text, blocks), entry)
    writes, removes, once, notes = {roadmap: new_text}, [], {}, []
    if team:   # 있던 과제의 INTENT.md 는 쓰지 않는다 — 바뀐 것은 손으로 고칠 글(todo)로, 옛 형식의 묶음 쓰기 · 지우기는 없다
        files, once, notes = team_write.update_files(top, team, old, new, changed, added, removed, idx, roadmap_rel, W)
        writes.update(files)
    else:
        for i in changed + added:
            path = rdir / (i + ".md")
            if new[i].kind == R.KIND_BUNDLE:
                text = R.render_bundle(new[i], idx, roadmap_rel, brief_rel, audit_rel)
                if not path.is_file() or path.read_text(encoding="utf-8") != text:
                    writes[path] = text
            elif i in old and old[i].kind == R.KIND_BUNDLE and path.exists():
                removes.append(path)
        removes += [rdir / (i + ".md") for i in removed
                    if old[i].kind == R.KIND_BUNDLE and (rdir / (i + ".md")).exists()]
    txn = Txn()
    checked = []   # 화면 줄은 거래 안에서 계산한다

    def body():
        for path, text in list(writes.items()) + list(once.items()):
            txn.ensure_dir(path.parent)
            txn.write(path, text)
        for path in removes:
            txn.remove(path)
        reasons = validate(top, roadmap)
        if reasons:
            raise Refused("검증 실패 — %s" % " / ".join(reasons))
        if team:
            checked.extend(_check_team_tree(top, team, base))

    run_txn(txn, body)   # 이 뒤로는 미리 계산한 줄을 내기만 한다
    if team:
        print("[spec-distill] 로드맵을 다시 나눴다: %s — %s · 과제 파일 %d개 씀(없어서 깐 파일 %d개 포함) — "
              "검사기 네 목록이 비었고 team 나무 검사를 통과했다"
              % (roadmap_rel, " · ".join(changes) or "순서만", len(writes) - 1 + len(once), len(once)))
    else:
        print("[spec-distill] 로드맵을 다시 나눴다: %s — %s · 묶음 %d개 씀 · %d개 지움"
              % (roadmap_rel, " · ".join(changes) or "순서만", len(writes) - 1, len(removes)))
    for line in notes + checked:
        print(line)
    if idx.k_by_order:
        print(RISK_ORDER_NOTICE)
    for line in todo:
        print(line)
    return EXIT_TODO if todo else 0


SCOPE_PREFIX = "- 범위: "


def migrated_text(old_text: str, read_bundle=None) -> str:
    """블록의 `- 범위: 한다 … / 안 한다 …` 한 줄만 하위 항목 꼴로 바꾸고 나머지 글자는 그대로 둔다.

    바꿀 수 없는 범위 줄(한다 · 안 한다 가 한 번씩이 아닌 꼴)이나 옮긴 뒤 블록 칸이 달라지는 경우는 Refused.
    `read_bundle` 은 옛 호출 꼴과 맞추려고 받을 뿐 쓰지 않는다 — 묶음 파일은 읽지도 고치지도 않는다."""
    _meta, blocks_before, _rec, _risk, errors = parse_roadmap(old_text)
    if errors:
        raise Refused("로드맵 형식 오류가 있어 옮기지 않는다 — %s" % " / ".join(errors))
    lines = old_text.splitlines(keepends=True)
    start = next((i for i, l in enumerate(lines) if l.rstrip("\r\n") == "## 에픽"), None)
    if start is None:
        raise Refused("`## 에픽` 절이 없다")
    end = next((j for j in range(start + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
    out, block = list(lines[:start + 1]), None
    for line in lines[start + 1:end]:
        body = line.rstrip("\r\n")
        eol = line[len(body):]
        if body.startswith("### "):
            block = body[4:].split(" — ", 1)[0]
        elif block is not None and body.startswith(SCOPE_PREFIX):
            value = body[len(SCOPE_PREFIX):]
            if not R.SCOPE_RE.fullmatch(value) or value.count(" / 안 한다 ") != 1:
                raise Refused("%s 의 범위가 `한다 … / 안 한다 …` 한 번씩이 아니라 옮길 수 없다: %r" % (block, value))
            m = R.SCOPE_RE.fullmatch(value)
            out.extend(["- 범위:" + eol, "  - 한다: " + m.group(1) + eol, "  - 안 한다: " + m.group(2) + eol])
            continue
        out.append(line)
    new_text = "".join(out + lines[end:])
    lost = set(quotes(old_text)) - set(quotes(new_text))
    if lost:
        raise Refused("옮기면 원문 인용이 사라진다 — %s" % " · ".join(sorted(lost)))
    after = parse_roadmap(new_text)
    blocks_after = after[1]
    if after[4] or [b["id"] for b in blocks_before] != [b["id"] for b in blocks_after]:
        raise Refused("옮긴 로드맵을 되읽으니 형식이 달라졌다 — %s" % " / ".join(after[4]))
    for x, y in zip(blocks_before, blocks_after):
        fx, fy = dict(x["fields"]), dict(y["fields"])
        for f in (fx, fy):
            if isinstance(f.get("범위"), list):
                f["범위"] = R.scope_text(f["범위"])
        if x["title"] != y["title"] or fx != fy:
            raise Refused("%s 블록의 칸이 옮기기 전과 다르다" % x["id"])
    return new_text


def cmd_migrate(a) -> int:
    roadmap = Path(os.path.realpath(a.roadmap))
    top = git_top(roadmap)
    rdir = roadmap.parent
    old_text = read(roadmap, keep_newlines=True)
    new_text = migrated_text(old_text, lambda n: read(rdir / n) if (rdir / n).is_file() else None)
    if new_text == old_text:
        print("[spec-distill] 옮길 것이 없다 — 블록이 이미 새 형식이다")
        return 0
    txn = Txn()

    def body():
        txn.write(roadmap, new_text)
        reasons = validate(top, roadmap)
        if reasons:
            raise Refused("검증 실패 — %s" % " / ".join(reasons))

    run_txn(txn, body)
    print("[spec-distill] 로드맵 블록을 새 형식으로 옮겼다: %s — 재분해 이력은 옮기지 않았다" % rel(top, roadmap))
    return 0


def check_counts(brief: str, audit: str, table_text: str, layout=None) -> dict:
    """분해안 표의 미배정 · 고아 · 모르는 번호(정렬된 목록). 셈은 roadmap_status 와 같다. 셀 수 없으면 FormatError ·
    TableError."""
    non_s, s_ids, _k = brief_universe(brief, audit)
    union = {i for row in R.parse_table(table_text, layout) for i in row.ids}
    return {"unassigned": sorted(non_s - union, key=id_sort_key),
            "orphans": sorted(s_ids - union, key=id_sort_key),
            "unknown_ids": sorted(union - non_s - s_ids, key=id_sort_key)}


def cmd_check(a) -> int:
    """파일을 쓰지 않는다 — brief 위험 줄 번호와(`--plan-table` 이 있으면) 표의 번호 셈만 줄로 낸다.
    결과물 · audit · 상태 파일 쪽 결함(못 읽음 · 번호를 셀 수 없음)은 표를 고쳐도 낫지 않으므로 첫 줄
    `brief-risk: FAIL 못 읽었다: <사유>` 로 내고, `roadmap-table: UNKNOWN` 은 표 자체의 결함과(`--out` 이 있으면) 표의 범위를
    원자료 사본에서 찾지 못할 때만 남긴다. `--out` 은 셈 줄 뒤에 과제마다 그 범위의 원문과 맡지 않은 줄을 낸다."""
    if a.out is not None and a.layout != team_layout.LAYOUT_TEAM:
        raise Usage("--out 은 --layout %s 과 함께만 쓴다" % team_layout.LAYOUT_TEAM)
    out_dir = Path(os.path.realpath(a.out)) if a.out is not None else None
    top = git_top(out_dir) if out_dir else None
    try:
        brief, audit = read(a.brief), read(a.audit)
    except Refused as exc:
        print("brief-risk: FAIL %s" % exc)
        return 1
    table_text, unreadable = None, None
    if a.plan_table:
        try:
            table_text = read(a.plan_table)
        except Refused as exc:   # 글자가 이미 「못 읽었다: <경로> (…)」 다
            unreadable = str(exc)
    try:
        brief_risk_numbers(brief_section(brief, "5"))
    except FormatError as exc:
        print("brief-risk: FAIL %s" % exc)
        return 1
    if table_text is not None:
        try:
            brief_universe(brief, audit)
        except FormatError as exc:
            unreadable = "못 읽었다: %s" % exc
    if unreadable:
        print("brief-risk: FAIL %s" % unreadable)
        return 1
    print("brief-risk: OK")
    ok = True
    if table_text is not None:
        try:
            counts = check_counts(brief, audit, table_text, a.layout)
            screen = team_write.original_screen(top, out_dir, R.parse_table(table_text, a.layout),
                                                sys.modules[__name__]) if out_dir else []
        except (R.TableError, Refused) as exc:
            ok = False
            print("roadmap-table: UNKNOWN %s" % exc)
        else:
            names = (("unassigned", "미배정"), ("orphans", "고아"), ("unknown_ids", "모르는 번호"))
            tally = " · ".join("%s %d" % (label, len(counts[key])) for key, label in names)
            if any(counts[key] for key, _ in names):
                ok = False
                print("roadmap-table: FAIL %s" % tally)
                for key, label in names:
                    if counts[key]:
                        print("  %s: %s" % (label, " · ".join(counts[key])))
            else:
                print("roadmap-table: OK %s" % tally)
            for line in screen:
                print(line)
    return 0 if ok else 1


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="roadmap_write.py",
                                 description="분해안 표로 로드맵 · 에픽 묶음을 쓰고 검증한다.")
    sub = ap.add_subparsers(dest="cmd")
    sub.required = True
    c = sub.add_parser("create")
    for flag in ("--brief", "--audit", "--plan-table", "--out", "--title", "--date"):
        c.add_argument(flag, required=True)
    c.add_argument("--approval", action="append", required=True)
    c.add_argument("--layout", choices=team_layout.LAYOUTS)
    c.add_argument("--base")
    c.add_argument("--journal", help="새로 만드는 파일 · 폴더의 자리를 줄마다 덧붙일 파일(single_roadmap.py 가 준다)")
    k = sub.add_parser("check")
    for flag in ("--brief", "--audit"):
        k.add_argument(flag, required=True)
    k.add_argument("--plan-table")
    k.add_argument("--layout", choices=team_layout.LAYOUTS)
    k.add_argument("--out")
    e = sub.add_parser("extract")
    e.add_argument("--roadmap", required=True)
    m = sub.add_parser("migrate")
    m.add_argument("--roadmap", required=True)
    u = sub.add_parser("update")
    for flag in ("--roadmap", "--brief", "--audit", "--plan-table", "--date", "--change"):
        u.add_argument(flag, required=True)
    u.add_argument("--approval", action="append", required=True)
    u.add_argument("--base")
    o = sub.add_parser("original")
    for flag in ("--brief", "--out"):
        o.add_argument(flag, required=True)
    o.add_argument("--framing-audit")
    o.add_argument("--base")
    o.add_argument("--journal", help="create 의 것과 같다")
    d = sub.add_parser("common-docs")
    for flag in ("--roadmap", "--base"):
        d.add_argument(flag, required=True)
    d.add_argument("--for-commit", action="store_true", help="커밋하기 전 — 커밋할 파일이 모자라면 3, 커밋하지 않고 남는 문서는 표준 오류로")
    j = sub.add_parser("job").add_subparsers(dest="job_cmd")
    j.required = True
    n = j.add_parser("new")
    for flag in ("--roadmap", "--name", "--branch", "--paths", "--goal"):
        n.add_argument(flag, required=True)
    n.add_argument("--not", dest="nots", action="append")
    n.add_argument("--base")
    y = j.add_parser("sync")
    y.add_argument("--result", required=True)
    for flag in ("--role", "--bundle-at", "--job-at", "--rules-at", "--ledger", "--plan-file", "--end"):
        y.add_argument(flag)
    return ap


def cmd_original(a) -> int:
    return team_write.cmd_original(a, sys.modules[__name__])


def cmd_common_docs(a) -> int:
    return team_write.cmd_common_docs(a, sys.modules[__name__])


def cmd_job(a) -> int:
    return {"new": team_write.cmd_job_new, "sync": team_write.cmd_job_sync}[a.job_cmd](a, sys.modules[__name__])


COMMANDS = {"check": cmd_check, "create": cmd_create, "update": cmd_update, "extract": cmd_extract, "migrate": cmd_migrate,
            "original": cmd_original, "common-docs": cmd_common_docs, "job": cmd_job}


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    a = build_parser().parse_args(argv)   # 사용법 오류는 argparse 가 rc 2 로 끝낸다
    # 거절 머리는 명령이 정한다 — 거절한 쪽은 머리를 모른다
    head = ("[spec-distill] 결과 파일을 맞추지 않았다 — " if (a.cmd, getattr(a, "job_cmd", None)) == ("job", "sync")
            else "[spec-distill] 로드맵을 쓰지 않았다 — ")
    try:
        return COMMANDS[a.cmd](a)
    except Usage as exc:
        print("[spec-distill] 사용법 오류 — %s" % exc, file=sys.stderr)
        return 2
    except (Refused, R.TableError, FormatError) as exc:
        print(head + "%s" % exc)
        return 1
    except Exception as exc:  # 쓰다 죽어도 성공(0)으로 내지 않는다 — 쓴 것은 run_txn 이 되돌렸다
        print(head + "내부 오류 %s: %s" % (type(exc).__name__, exc))
        return 1


if __name__ == "__main__":
    sys.exit(main())
