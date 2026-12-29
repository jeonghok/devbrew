---
paths:
  - "shared/**"
---

# 공유 정본의 계약

- **여기 파일을 바꾸면 그것을 싣는 플러그인 모두의 설치본이 바뀐다.** 어느 플러그인이 싣는지는 `git ls-files -s plugins` 의 `120000` 줄로 본다. 판 올림은 `CLAUDE.md` 를 따른다.
- **서로 부르는 파일은 함께 링크한다.** 하나를 빼면 설치본에서 옆 파일을 찾지 못한다. 옆 파일을 새로 부르게 만들면 싣는 플러그인마다 링크를 더한다. 무엇이 함께 가야 하는지는 그 파일의 import 와 옆 파일을 부르는 자리에서 본다. 다른 폴더의 파일이나 플러그인마다 따로 두는 파일일 수도 있다(`codex/codex_review.py` 는 `settings/model_tier.py` · `worktree/qg-worktree.sh` 와 플러그인의 `codex-killswitch.conf` 를 부른다).
- **`docreview/` 의 agent, `python/devbrew-python.sh`, `gc/gc_common.py` 는 사본으로 나간다.** 고치면 `copy-of:` 줄이 있는 사본도 똑같이 고친다.
- **`suite-lock/suite_lock.py` 의 명령줄 · 종료 코드 · `run` 이 내는 `[suite-lock]` 줄은 약속이다.** quality-gates 의 `with-suite-lock.sh` 가 그 글자로 출력을 가른다.
- **차등 테스트를 끄는 변수 `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` 의 이름을 바꾸면 옛 이름도 계속 읽는다.** 읽지 않으면 꺼 둔 사용자에게 말없이 다시 켜진다.
