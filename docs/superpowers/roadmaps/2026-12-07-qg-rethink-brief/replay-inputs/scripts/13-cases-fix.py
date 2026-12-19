"""E4 — 수정 PR 표본의 원래 PR 범위 표 만들기. 시작은 머지 직전 main 과 브랜치 끝의 갈라진 자리(merge-base)다 —
브랜치가 main 을 따라잡지 않은 채 머지됐으면 `O^1..O^2` 두 점 diff 에 main 쪽 변경이 거꾸로 섞이기 때문이다."""
import subprocess

CR = "<REPO>"
OUT = "<E4>/cases-fix.tsv"
# 원래 PR · 머지 커밋 · 그 결함을 고친 수정 PR(드러난 길)
CASES = [
    ("212", "b9338cceecc2a710425ae51566261a654f936016", "344(쓰다가)"),
    ("254", "1798366d93a452ba43abdcd6e279bea12a3be315", "465(쓰다가)"),
    ("346", "79596e51a01c12765a17371b8205682d7947eed7", "464(쓰다가) · 425(쓰다가)"),
    ("194", "160b6e27fcdb881d047bb0f16b0014c4a2b7bbb2", "428(쓰다가)"),
    ("226", "800e92cdde62588149c9baeab3787a8a160c0073", "245(쓰다가) · 260(나중 리뷰)"),
    ("338", "f4fdcdf025998b5a044c0fa4b56e6ed9df84cf5d", "349(다른 도구)"),
    ("324", "f6c2ddb3d5e609c8d614f4c0c64a696cb5bccf0d", "327(나중 리뷰)"),
    ("222", "e1121661b6dfc5f265bc0fc7af9e86bca0de8371", "263(나중 리뷰)"),
    ("244", "c98bd386753a2881548d1d616ac77a804b61b86a", "262(나중 리뷰)"),
    ("251", "fc9cf33e5ba04acbbd66688bcbce8a1379ba43b2", "259 · 261 · 440(나중 리뷰)"),
]


def git(*a):
    return subprocess.run(["git", "-C", CR, *a], capture_output=True, text=True, errors="replace").stdout.strip()


rows = []
for pr, m, fixes in CASES:
    subj = git("log", "-1", "--pretty=%ad %s", "--date=short", m)
    assert f"#{pr} " in subj, (pr, subj)
    p1, p2 = git("rev-parse", m + "^1"), git("rev-parse", m + "^2")
    base = git("merge-base", p1, p2)
    files = len(git("diff", "--name-only", base, p2).splitlines())
    lines = len(git("diff", base, p2).splitlines())
    commits = git("rev-list", "--count", f"{base}..{p2}")
    rows.append((pr, base, p2, str(files), str(lines), commits, subj[:10], "같음" if base == p1 else "다름", fixes))

with open(OUT, "w", encoding="utf-8") as fh:
    for r in rows:
        fh.write("\t".join(r) + "\n")
print("PR    파일  diff줄  커밋  머지일      시작=머지직전main  고친 수정 PR")
for r in rows:
    print(f"#{r[0]:<4} {r[3]:>4} {r[4]:>7} {r[5]:>5}  {r[6]}  {r[7]:<6}  {r[8]}")
