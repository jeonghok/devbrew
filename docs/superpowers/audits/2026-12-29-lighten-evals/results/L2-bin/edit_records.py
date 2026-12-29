import sys
from pathlib import Path
R=Path(sys.argv[1]); D="2026-12-29"; N="PR #<번호 — PR 을 열 때 채운다>"
V="판정: 사용자 결정(2026-12-29 — agent 의 도구 제한을 없앤다)으로 지킬 문장이 없어짐"
Q="plugins/quality-gates/tests/"; S="plugins/spec-distill/tests/"
rows=[
(Q+"test_agent_frontmatter_keys.sh 의 L1 · L2 · L3", "agent 마다 `tools:` 목록이 정해진 한 줄 꼴로 있고, 쓰기 · 셸 · agent 띄우기 · MCP 서버 전체가 근거 표시 없이 들어가지 않으며, `allowedTools` · `allowed-tools` 같은 키를 쓰지 않는다", V, "없음 — 받아들임. frontmatter 가 YAML 로 읽히고 중복 키가 없는 것은 같은 파일이 계속 잰다"),
(Q+"test_agent_tools_lock_mutation.sh", "위 확인이 우회 꼴마다 실패를 낸다", V+"(재던 확인이 없어졌다)", "없음 — 받아들임. 남은 확인이 깨진 네 가지를 알아보는 것은 test_agent_frontmatter_keys.sh 가 스스로 잰다"),
(Q+"test_agent_tools_lock_differential.sh", "위 확인이 읽은 `tools:` 값과 YAML 파서가 읽은 값이 같다", V+"(재던 확인이 없어졌다)", "없음 — 받아들임"),
(Q+"test_law2_prose.sh", "활성 문서가 도구 제한을 없는 필드 `allowedTools` 나 `disallowedTools` 배열로 설명하지 않고, 저술 가이드가 `tools:` 목록으로 가두라고 말한다", V, "없음 — 받아들임"),
(Q+"test_security_reviewer_persona.sh 의 도구 · 웹 금지 단언", "보안 리뷰어에 쓰기 도구와 웹 도구가 없고, 웹이 없는 까닭이 본문에 적혀 있다", V, "없음 — 받아들임"),
(Q+"test_artifact_adversarial_frontmatter.sh · test_artifact_critic_frontmatter.sh · test_code_recritic_frontmatter.sh · test_plain_field_path.sh ① · test_artifact_critique_truths.sh 의 adversarial `tools:` · harness/test_skill_orchestration_behavior.sh 의 code-recritic 도구 확인", "quality-gates 리뷰어 넷의 도구가 Read · Grep · Glob 뿐이다", V, "없음 — 받아들임"),
(S+"test_brief_agents.sh 의 AC4 · L · L+ · M · M-web", "브리핑 자리 agent 다섯에 쓰기 · 셸 · agent 띄우기 · MCP 도구가 없고, 문서 리뷰어 셋 가운데 웹 도구는 doc-critic-web 에만 있다", V, "도구는 없음 — 받아들임. doc-critic 이 웹을 쓰지 않는다는 글은 plugins/spec-distill/tests/test_reviewing_brief_skill.sh 의 「웹(사실)」"),
(S+"test_blind_spot_prober_frontmatter.sh · test_coverage_mapper_frontmatter.sh · test_steelman_builder_scope.sh · test_research_agents_frontmatter.sh · test_epic_conductor_skill.sh 의 `tools:` 단언", "조사 · 판정 agent 여섯과 통합 리뷰어의 도구 목록이 정해진 것과 같고 금지 도구가 없다", V, "없음 — 받아들임"),
("shared/tests/test_docreview_agents.sh 의 `tools` · `disallowedTools` 단언", "문서 리뷰어 정본 셋의 도구 목록이 정해진 것과 같고, 웹 사본의 것은 doc-critic 의 것에 웹 둘을 더한 것이다", V, "없음 — 받아들임"),
]
p=R/"docs/removed-tests.md"; t=p.read_text(encoding="utf-8"); assert t.endswith("\n")
p.write_text(t+"".join(f"- {D} · {a} · 지키던 것: {b} · {c} · 지금 지키는 것: {d} · {N}\n" for a,b,c,d in rows),encoding="utf-8")
def log(name, first, body):
    p=R/f"plugins/{name}/CHANGELOG.md"; t=p.read_text(encoding="utf-8"); assert t.count("\n"+first)==1 and "[Unreleased]" not in t
    p.write_text(t.replace("\n"+first,"\n## [Unreleased]\n\n### Changed\n"+body+"\n"+first,1),encoding="utf-8")
log("quality-gates","## [19.23.3]","- **리뷰어 agent 넷이 메인 세션과 같은 도구를 쓴다** — `security-reviewer` · `code-recritic` · `artifact-critic` · `artifact-adversarial` 에서 `tools:` 줄을 지웠다. 전에는 읽기 도구 셋만 있어 웹을 찾거나 명령을 돌리지 못했다. 고치지 않는 것과 레포 내용 · 비밀값을 밖으로 보내지 않는 것은 이제 도구가 아니라 agent 의 글이 지킨다.\n- **`DEVBREW_QUALITY_GATES_DISABLE_WEB=1` 이 이 플러그인 agent 넷의 웹도 끈다** — 전에는 agent 에 웹이 없어 codex 의 웹 검색만 껐다. agent 가 스스로 변수를 본다.\n")
log("spec-distill","## [13.33.2]","- **agent 열이 메인 세션과 같은 도구를 쓴다** — 조사 · 판정 agent 여섯, 문서 리뷰어 셋, 통합 리뷰어에서 `tools:` 줄을 지웠다. 전에는 읽기 도구만 있거나 거기에 웹 도구가 더해져 있었다. 고치지 않는 것과 레포 내용 · 비밀값을 밖으로 보내지 않는 것은 이제 도구가 아니라 agent 의 글이 지킨다.\n- **`DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 은 전처럼 agent 의 웹을 끈다** — 새로 웹을 갖게 된 `repo-researcher` · `saturation-judge` · `doc-recritic` · `integration-reviewer` 는 변수를 스스로 보고, `doc-critic` 은 늘 웹을 쓰지 않는다.\n")
print("ok")
