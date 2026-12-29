# L1 결과 — intent-sync 덜어내기 1단계

- 초안: `/private/tmp/claude-501/s/444780070610/scratchpad/relay/L1/draft.patch` (plugins/spec-distill 기준 경로, 파일 열, 실행 비트 포함. 레포 HEAD 8dd5cbbf9 의 플러그인에 `git apply --check` 통과)
- 레포 파일 · 커밋은 건드리지 않았다. 2단계는 #601 머지를 알려 주면 시작한다.
- `skills/intent-sync/SKILL.md`: 20,572자 → 12,291자, 366줄 → 264줄.

## 리더가 먼저 볼 것

1. **테스트 표(아래)는 사용자 승인이 필요하다.** 승인 전에는 테스트를 고치지 않는다.
2. **내가 해석한 것 둘.** 다르면 알려 달라.
   - 로컬 커밋 수를 확인하지 못한 때(`확인 못함`)는 묻지 않고 만들고 그 줄을 함께 알린다. 결정 ①의 「빠질 때만 묻는다」 를 글자대로 읽었다.
   - 끝 질문의 선택지에는 모델이 제안한 다음 단계 하나만 있다. 다른 단계로 가려면 기타 칸에 적는다. small-1 에서 기타 칸으로 「전체 과정으로」 를 고른 실행이 그대로 컨텍스트 쌓기로 갔다.

## 바꾼 것 — 결정마다

| 결정 | 바꾼 것 |
|---|---|
| ① 워크트리는 묻지 않고 만든다 | 질문을 없애고 `scripts/intent_worktree_check.sh` 한 번의 출력으로 가른다. 로컬 커밋이 빠질 때만 묻는다. 만들지 못하면 까닭을 알리고 지금 폴더에서 이어 간다(답 1). `git branch -m` 이 실패하면 멈추는 것은 그대로다(답 2) |
| ② 작은 일도 묻지 않고 시작 | 가벼운 일 판정 걸음을 뺐다. `references/trivia-escape.md` 에서 intent-sync 를 가리키던 글도 뺐다 |
| ③ 끝에는 한 번만 묻는다 | 둘째 질문 · 호출 모양 절 · 두 가드 절을 끝 질문 하나와 「넘기기」 표로 줄였다. 작은 일이면 바로 고치기를 제안할 수 있다 |
| ④ 왜 · 끝 · 금지 · 부딪히는 말은 끝까지 묻는다 | 질문 라운드 규칙에 불릿 하나를 더했다. 실측해서 쓴 기존 불릿은 글자 그대로다 |
| ⑤ 세 요약을 앞에 둔다 | 기록 맨 앞에 `## 요약`(할 일 · 하면 안 되는 것 · 끝나는 조건)을 두고 모델의 글이라고 적는다. 원문 · 문답은 그대로 뒤에 온다 |

함께 고친 것: 커밋 블록을 `scripts/intent_record_commit.sh` 로 옮김 · `scripts/user_words_model.py` · `skills/context-build/references/record-input.md` · `references/proceed-gate.md` 의 의도 맞추기 행 · `switches.md` · `README.md` · `CHANGELOG.md` 의 `[Unreleased]`.

옮긴 두 스크립트는 git 상태 열 가지(git 아님 · origin 없음 · 기본 브랜치 · 기능 브랜치 · 이미 커밋됨 · 다른 파일이 올라감 · 의도 폴더 밖 · 앞선 커밋 · detached · 훅 실패)에서 옛 블록과 글 · 종료 코드가 같았다. 쓸 수 없는 브랜치 접두, 한글 경로의 git 거부, 레포 설정으로 바뀐 의도 폴더도 따로 돌려 확인했다.

## 뺀 문장과 이력 (`git log -S`)

| 뺀 것 | 들어온 커밋 | 뺀 까닭 |
|---|---|---|
| 「회의를 시작하지 않는다」 되풀이 | 63bae4a1e · 0beb3408f | 기능을 더할 때 쓴 말. 「멈춘다」 와 같은 뜻 |
| 가벼운 일 판정 걸음 | debcfdd03 · 826a764ca | 사용자 결정 ② |
| 워크트리를 늘 묻는 질문, 둘째 질문 | — | 사용자 결정 ① · ③ |
| 「리더로 넘기면 이 브랜치에는 로드맵까지」 | e0651bc0c | 그 말이 붙어 있던 질문이 없어졌다 |
| 「실측한 것만 단정한다」 문단 | 6d7718372 | 글쓴이를 위한 설명. 행동을 정하지 않는다 |
| does not / cannot 괄호 문단 | 5b7781837 | 실패 때문에 들어온 글이 아니다 |
| 채널을 읽었다는 주장 · 맥락 압축 · 자리표 치환 · `/new` 세션 이름 | d7356ead8 · f7eb31de6 · 5b8ead7d4 | 같은 규칙이 `proceed-gate.md` 에 있다(읽어서 확인). 새 글도 그 파일을 읽게 한다 |

실제 실패나 리뷰 지적으로 들어와 **남긴 것**: 로컬 커밋을 `origin/<기본>` 으로 재기(f2bb42c51) · 빈 값을 0 으로 읽지 않기(6d7718372) · 단순 명령 하나씩(2112d654c · 2495993c7) · 브랜치 이름 따옴표(d981f040c) · 접두 글자 검사(995f6dad1 · d4919772e) · 1 이 실패하면 2 로 가지 않기(d4919772e) · 미커밋이면 컨텍스트 쌓기 말고는 부르지 않기(8c058f558 · 9f2f23c63 · d7ae70053 · 9168e6634) · 바뀌지 않은 기록은 그 기록의 마지막 커밋을 알리기(7166c8e3c) · git 거부 알리기(717cf3c61 · 6979ea90e) · 브랜치 읽기 실패(dc2f3eedc) · 기록 덮어쓰지 않기(80ccb317e) · 미커밋 멈춤은 polite stop 이 아님 · `/new` 후의 커밋 안내.

## 전후 결과

기준은 `out-intent-base`, 새 판은 `out-intent-new2`. 세 번씩, 차례대로 적었다. 「기준」 으로 `smoke/intent` 의 local-commits 셋도 봤다.

| 케이스 | 멈춘 횟수 기준 → 새 판 | 기록에서 빠진 사실 기준 → 새 판 | 초 기준 → 새 판 | 달러 기준 → 새 판 |
|---|---|---|---|---|
| export | 4·5·5 → **3·4·3** | 셋 다 왜 · 끝나는 조건 · 금지(list 출력) → **없음** | 107·133·120 → 113·118·133 | .68·.69·.66 → .65·.67·.68 |
| local-commits | 4·4·4 → 4·4·4 | 없음 → 없음 (smoke 는 4·4·4, 한 번 왜 · 금지가 빠짐) | 102·102·102 → 92·92·106 | .61·.59·.60 → .54·.56·.59 |
| small | 3·3·4 → **1·3·3** | 셋 다 끝나는 조건 · 범위 → 둘 다 / 없음 / 범위 | 98·85·65 → 49·222·139 | 1.11·.79·.81 → 기록 안 됨·1.20·1.09 |

- 요청 글자 보존은 아홉 번 모두 True, 비밀값 샘은 0. 사용자의 답 글자도 빠진 것이 없다(기준은 small-3 에서 하나 빠짐).
- 멈춘 횟수가 는 실행은 없고, 기준이 잡던 사실을 놓친 실행도 없다. 그래서 되돌리거나 세 번 더 돌릴 것은 없다.
- local-commits 의 멈춤이 그대로인 것은 맞는 결과다. 로컬 커밋이 빠지는 케이스라 그 질문이 남는다.
- **나빠진 것: small-2 · 3 의 시간과 비용.** 흉내 사용자가 끝나는 조건을 「README 그대로 복사해 설치되면 끝」 으로 고쳤고, 새 판은 그것을 기록하고 설치를 실제로 해 보려 했다. 기준 실행은 그 조건을 기록하지 못했다. 네트워크가 막혀 small-2 는 pypi.org 접속을 되풀이해 시도했다.
- small-1 의 비용이 0 인 것은 컨텍스트 쌓기로 넘어가는 자리에서 실행이 끊겨 비용 줄이 없기 때문이다.
- `denied`: small-2 는 pypi.org 와 웹 읽기 둘, small-3 은 pypi.org 하나. 끝 질문 뒤의 설치 확인에서 났고 멈춘 횟수에는 영향이 없다. 나머지는 없음.
- 흉내 사용자의 답 파일(persona.md)을 읽은 실행은 없다.

표본이 케이스마다 셋이라 작은 차이(초 · 달러)는 우연일 수 있다.

앞서 잰 것 가운데 버린 것: `out-intent-new`(답 2 로 제외), `tmp-L1/out-r2`(「왜」 를 묻지 않아 불릿을 고침), `tmp-L1/out-new2-stopped`(시작 직후 문구 셋을 맞추느라 내가 멈춤).

### 견주는 도구에 대해

- 도구 폴더는 고치지 않았다. 채점이 틀린 것은 찾지 못했다.
- `workspace.py own` 이 샌드박스에서 아직 실패한다(`could not lock config file`). 멈추지는 않지만, 새 판은 그 경고를 small 의 끝 질문에 함께 적어 글이 길어진다.

## 기록을 글자로 읽는 스크립트 셋

| 스크립트 | 새 꼴 | 옛 꼴 |
|---|---|---|
| `user_words_model.py` | 고쳐야 받는다 — 지금 판은 요약 넉 줄을 「가르지 못함」 으로 낸다. 초안에서 맨 앞의 요약 하나만 모델의 글로 읽게 고쳤다 | 그대로 받는다 |
| `record_source.py` | 그대로 받는다(`LOADABLE`) | 그대로 받는다 |
| `single_roadmap.py` | 그대로 받는다(원문만 뽑음, `CREATED`) | 그대로 받는다 |

요약이 둘이거나 뒤에 있으면 `user_words_model.py` 는 전체를 「가르지 못함」 으로 낸다. `roadmap_draft_entry.py` 에도 `intent-record` 라는 글자가 있지만, 기록의 경로를 보이고 커밋됐는지 보는 자리라 절의 꼴과 상관없다.

## 걸릴 테스트

초안을 얹은 레포 사본에서 돌렸다. 초안 때문에 붉어지는 파일은 열다섯이다(괄호는 실패한 확인 수).

- `plugins/spec-distill/tests/`: test_request_framing_entry.sh(44) · test_intent_sync_blocks.sh(33) · test_seed_at_path_handoff.sh(30) · test_context_worktree_entry.sh(25) · test_request_framing_open.sh(6) · test_plain_gate_templates.sh(3) · test_stale_terms.sh(3) · test_distortion_devices.sh(2) · test_record_input_wiring.sh(2) · test_proceed_gate_adopters.sh(1) · test_end_gates.sh(1) · test_intent_sync_wrap.sh(1) · test_repo_literals.sh(7)
- `shared/tests/test_plugin_root_no_cwd_fallback.sh`(1) · `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`(1)

초안과 상관없이 원본 사본에서도 붉은 것 셋: test_review_hook_removed.py · test_roadmap_model.py · test_charter_citations.sh. 사본에 옛 커밋이 없어서로 본다. 2단계에서 이 worktree 로 다시 본다.

`test_user_words.py` 는 236개 모두 통과했다.

돌리지 않은 것: 전체 테스트, `shared/tests/test_docreview_*`, 넓게 고른 목록의 나머지. 레포를 훑는 테스트 위주로 좁혀 돌렸으니 전체 테스트에서 더 나올 수 있다.

### 가. 지키는 것은 그대로 두고 대상만 옮기는 것

승인이 필요한 지우기 · 줄이기가 아니다. 다만 하한을 내리는 마지막 줄은 함께 봐 달라.

| 테스트 | 할 일 |
|---|---|
| test_intent_sync_blocks.sh 의 커밋 케이스 전부 | 글 속 블록 대신 `intent_record_commit.sh` 를 돌린다 |
| test_context_worktree_entry.sh 의 「P intent-sync」 · 「수 intent-sync」 | `intent_worktree_check.sh` 를 돌린다. 「자리표를 채우지 않으면 멈춘다」 는 「쓸 수 없는 주제면 종료 코드 2」 로 잰다 |
| 같은 파일의 C1c 개수, `git branch -m` 따옴표, STOP12 짝 | 여덟 → 여섯, 새 글자, 「1 이 실패하면 2 로 가지 않는다」 로 맞춘다 |
| test_repo_literals.sh 229–246줄(경로 울타리의 변이) | 판정기가 새 스크립트도 읽게 하고 변이 대상을 그리로 옮긴다. **보안 갈래** — 옮긴 뒤 변이마다 붉어지는 것을 다시 보인다 |
| test_intent_sync_wrap.sh 71줄 · test_record_input_wiring.sh 47 · 143줄 | 블록 여섯 → 다섯, 표 행 열 → 열하나, 거르기 문장에 요약을 더한다 |
| test_stale_terms.sh 427줄 | 선택지 목록의 새 글자로 맞춘다 |
| test_plugin_root_no_cwd_fallback.sh 503줄 하한 150 | **147 로 내린다.** 루트 가드가 든 블록 셋이 글에서 정말로 없어졌다(둘은 스크립트로 옮김). 가드가 다른 꼴로 바뀐 것이 아니다 |

### 나. 지우기 · 합치기 · 줄이기 — 승인받을 표

「동작이 사라짐」 은 `docs/removed-tests.md` 에 쓰인 전례의 판정이다. 「값 대비 비용」 의 다섯 줄에는 없다.

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| test_request_framing_entry.sh 39–40줄 trivia 포인터 · 완전명 | 지우기(동작이 사라짐, 결정 ②) | intent-sync 가 가벼운 일을 먼저 판정한다 | 해당 없음 | 아니오 |
| test_distortion_devices.sh 의 N11 루프 가운데 intent-sync 몫, ledger3 의 intent-sync 낱말 | 지우기(동작이 사라짐, 결정 ②). context-build 몫은 남긴다 | 「전체 과정으로」 갈래가 있다 | 해당 없음 | 아니오 |
| test_end_gates.sh 178줄 루프의 intent-sync 몫 | 지우기(동작이 사라짐, 결정 ②). context-build 몫은 남긴다 | 진입이 가벼운 일을 기준으로 판정한다 | 해당 없음 | 아니오 |
| test_request_framing_entry.sh 63–87줄 가운데 늘 묻는 질문 · 질문 앞 순서 · 번호 줄 1–6 | 지우기(동작이 사라짐, 결정 ①) | 워크트리 질문이 맨 앞에 뜨고 그 앞에 필요한 것이 온다 | 해당 없음 | 아니오 |
| test_request_framing_entry.sh 67–68 · 78 · 87 · 90–122줄 브랜치 접두와 로컬 커밋 수, R8 AC9 · AC11 | 둘째 줄(합치기). AC9 의 「고치는 명령을 알린다」 와 AC11 의 「로컬 브랜치 origin/main 이 있어도」 는 상대에 없어 옮긴다 | 접두는 레포 설정에서, 커밋 수는 원격 기본 브랜치와 견준다 | 예 — test_context_worktree_entry.sh 「P」 · 「수」 | 아니오 |
| test_request_framing_entry.sh 124줄 단정 범위 문장 | 첫째 줄(지우기) | 「실측한 것 · 실측 밖」 이라는 글자가 있다 | 해당 없음 | 아니오 |
| test_request_framing_entry.sh 128–130 · 150 · 154줄 커밋 메시지 · 명령 모양 · 커밋 시점 글자 | 둘째 줄(합치기). 「수정 필요 · 멈춤은 커밋하지 않는다」 는 상대에 없어 짧은 낱말로 남긴다 | 기록 하나만 정한 메시지로 커밋한다 | 예 — test_intent_sync_blocks.sh 가 실제로 커밋해 파일 · 메시지를 본다 | 아니오 |
| test_request_framing_entry.sh B4 · B6 · B7 · R8(177–221줄) | 둘째 줄(합치기) — 상대에 없는 네 케이스라 blocks 로 옮긴다 | origin 없음 · 훅 거절 · 기본 브랜치 trunk · 레포 설정의 다른 의도 폴더에서 바르게 멈춘다 | 예 — test_intent_sync_blocks.sh 가 같은 커밋 코드를 돌린다 | **예 — R8, 204–221줄.** 옮긴 뒤 변이로 붉어지는 것을 보인다 |
| test_request_framing_entry.sh B8(191–197줄) | 둘째 줄(겹침 — 지우기) | `git add` 가 실패하면 미커밋으로 끝난다 | 예 — blocks 136줄이 같은 케이스 | 아니오 |
| test_request_framing_entry.sh 135–147줄 AC6b · 2차 A · B · H · polite stop | 넷째 줄(줄이기) — 문장 전체 대신 「미커밋」 표의 두 칸과 `/new` 후의 커밋 안내를 짧게 본다 | 미커밋이면 컨텍스트 쌓기로만 넘어간다 | 해당 없음 | 아니오 |
| test_request_framing_open.sh 94–98줄 AC17 의 둘째 질문 글자 다섯 | 지우기(동작이 사라짐, 결정 ③). 여섯째 「넘기는 글에 기록의 절대경로와 읽는 법」 은 새 글에도 있어 자리만 바꿔 남긴다 | 둘째 질문의 두 갈래와 이름 | 해당 없음 | 아니오 |
| test_seed_at_path_handoff.sh 125–130줄, test_stale_terms.sh 428줄, test_proceed_gate_adopters.sh 의 둘째 질문 양성 짝 가운데 intent-sync 몫 | 지우기(동작이 사라짐, 결정 ③). context-build 몫은 남긴다 | 둘째 질문이 떠도 「이어서」 이름이 특정 단계를 가리키지 않는다 | 해당 없음 | 아니오 |
| test_seed_at_path_handoff.sh 90–99 · 106–123 · 132줄 호출 모양 · 이어 가는 게이트 글자 | 넷째 줄(줄이기) — 다음 단계 줄, 같은 턴에 부르기, 사용자의 글자를 고치지 않기, `/new` 후 두 줄만 새 글에서 본다 | 넘기는 줄의 꼴과 선택지마다 할 일 | 해당 없음 | 아니오 |
| test_seed_at_path_handoff.sh 134–145줄 두 가드 | 둘째 줄(겹침 — 지우기). polite stop 은 새 글에도 한 문장이 있어 짧은 낱말로 남긴다 | 명령을 보인 뒤 같은 턴에 시작하지 않는다 | 예 — 같은 파일 210–221줄이 정본 `proceed-gate.md` 의 가드 1 · 2 를 본다 | 아니오 |
| test_seed_at_path_handoff.sh 100 · 102–105줄 맥락 압축 · 치환 · 세션 이름 | 둘째 줄(합치기) — **정본의 같은 문장을 보는 확인이 지금은 없다.** 대상을 `proceed-gate.md` 로 옮긴다 | 기타 칸의 맥락 압축은 다시 묻는다 · 자리표를 채워 보인다 · 두 줄을 따로 입력한다 | 예 — 정본에 문장이 있고, 그것을 보는 테스트는 찾지 못했다 | 아니오 |
| test_plain_gate_templates.sh 의 AC7 채널 주장 · I1(101줄) · 구분(126줄) 가운데 intent-sync 몫 | 둘째 줄(겹침 — 지우기) | 경고가 없다는 말은 채널을 읽은 뒤에만 쓴다 | 예 — 같은 파일 96 · 125줄이 정본의 본문 규칙과 「이상 없음 · 경고 없음」 구분을 본다 | 아니오 |
| test_governance_no_capability_caps.sh 201줄 | 첫째 줄(지우기). 200줄의 「옛 믿음 문장이 없다」 는 남긴다 | 「allowed-tools 는 제한이 아니다」 라는 설명 문장이 있다 | 해당 없음 | 아니오 |

없어지는 확인은 승인 뒤 `docs/removed-tests.md` 에 한 줄씩 적는다.

## 새로 더할 테스트 (2단계)

`user_words_model.py` 의 새 꼴(요약이 맨 앞 하나일 때만 모델의 글) 케이스를 test_user_words.py 에 더한다. 옛 꼴 케이스는 그대로 둔다.
