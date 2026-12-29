import sys
from pathlib import Path
R = Path(sys.argv[1])
def rd(p): return (R/p).read_bytes().decode("utf-8")
def wr(p, t): (R/p).write_bytes(t.encode("utf-8"))
def one(p, t, s):
    if t.count(s) != 1: sys.exit(f"{p}: {t.count(s)}건 — {s[:90]!r}")
def sub(p, *pairs):
    t = rd(p)
    for a, b in pairs: one(p, t, a); t = t.replace(a, b)
    wr(p, t)
def cut(p, start, end, new=""):
    """start 부터 end 앞까지를 new 로 바꾼다."""
    t = rd(p); one(p, t, start); i = t.index(start); j = t.index(end, i + 1); wr(p, t[:i] + new + t[j:])
def dellines(p, *prefixes):
    t = rd(p).splitlines(True)
    for x in prefixes:
        hit = [i for i, l in enumerate(t) if l.startswith(x)]
        if len(hit) != 1: sys.exit(f"{p}: {len(hit)}줄 — {x!r}")
        del t[hit[0]]
    wr(p, "".join(t))
Q = "plugins/quality-gates/tests/"; S = "plugins/spec-distill/tests/"

# ── 지우기 ──
wr(Q+"test_agent_frontmatter_keys.sh", (Path(__file__).parent/"frontmatter_keys_new.sh").read_text(encoding="utf-8"))
for f in ("test_agent_tools_lock_mutation.sh", "test_agent_tools_lock_differential.sh", "test_law2_prose.sh"):
    (R/(Q+f)).unlink()

# ── qg 줄이기 · 고쳐 쓰기 ──
for a in ("adversarial", "critic"):
    f = Q+"test_artifact_%s_frontmatter.sh" % a
    dellines(f, "assert_file_grep \"$A\" '^tools:", "assert_file_absent \"$A\" '^disallowedTools:'", "assert_file_absent \"$A\" '^tools:")
sub(Q+"test_artifact_adversarial_frontmatter.sh", (" + read-only + verdict schema.", " + verdict schema."))
sub(Q+"test_artifact_critic_frontmatter.sh", ("(모델은 띄울 때 등급에서) + read-only.", "(모델은 띄울 때 등급에서) + 역할과 출력 꼴."), (" (Law 2 role framing)", ""))
f = Q+"test_code_recritic_frontmatter.sh"
dellines(f, "assert_grep \"$fm\" '^tools:", "assert_not_grep \"$fm\" '^(allowedTools|disallowedTools):'", "print(\"tools=%s\"", "assert_grep \"$parsed\" '^tools=")
sub(f, ("쓰기 도구를 가지면 Law 2 위반이고, model 키를", "model 키를"),
    ("# frontmatter 가 YAML 로 파싱되지 않으면 런타임은 전 도구로 싣는다 — 그래서 tools · model 을\n# 줄 grep 과 YAML 파서 양쪽에서 잰다.\n", "# model 은 줄 grep 과 YAML 파서 양쪽에서 잰다.\n"),
    ("# YAML 파서가 보는 값 — 줄 grep 이 맞아도 파싱이 깨지면 런타임은 전 도구로 싣는다.\n", "# YAML 파서가 보는 값.\n"))
f = Q+"test_security_reviewer_persona.sh"
dellines(f, "assert_count_ge \"grep -c '^tools:", "assert_file_absent \"$PERSONA\" '^allowedTools:'", "assert_file_absent \"$PERSONA\" '^disallowedTools:'",
    "assert_file_absent \"$PERSONA\" '^tools:.*(Write", "assert_file_grep \"$PERSONA\" '^tools: Read", "assert_file_grep \"$PERSONA\" 'you have no web tools'", "assert_file_grep \"$PERSONA\" 'would create an exfil")
cut(f, "# AC4 — 억제 유지 락", "# Canonical schema keys present")
sub(f, ("""assert_eq "$(grep -c '^tools:' "$PERSONA")" "1" "C-1: tools: 줄은""", """assert_eq "$(grep -c '^name: security-reviewer$' "$PERSONA")" "1" "C-1: name: 줄은"""))
f = Q+"test_plain_field_path.sh"
cut(f, "# ① 리뷰어 도구 목록은", "# ② 보안 리뷰어")
sub(f, (" plugins/quality-gates/agents/security-reviewer.md plugins/quality-gates/agents/code-recritic.md", ""),
    ('  "$Q/agents/security-reviewer.md"\n  "$Q/agents/code-recritic.md"\n', ""),
    ('SEC="$REPO_ROOT/${SCANNED[2]}"\nRECRITIC="$REPO_ROOT/${SCANNED[3]}"\n. "$REPO_ROOT/${SCANNED[4]}"', '. "$REPO_ROOT/${SCANNED[2]}"'),
    ("# ② 보안", "# ① 보안"), ("# ③ 비코드", "# ② 비코드"), ("# ④ 표", "# ③ 표"), ("# ⑤ 같은", "# ④ 같은"))
f = Q+"test_artifact_critique_truths.sh"
sub(f, (" plugins/quality-gates/agents/artifact-adversarial.md\n# AC2 — 문서 비평 skill 의 adversarial 도구 서술이 실제 tools: 와 맞다.", "\n# AC2 — 문서 비평 skill 이 adversarial 에게 넘기는 경로를 사실대로 말한다."),
    ("  printf '%s\\n' plugins/quality-gates/agents/artifact-adversarial.md\n", ""), ('"egress 문장은 경로를', '"adversarial 문장은 경로를'), ('"egress 문장 양성 짝', '"adversarial 문장 양성 짝'))
cut(f, 'tools="$(sed -n', "# E2c 는 경로 문자열을")
f = Q+"harness/test_skill_orchestration_behavior.sh"
cut(f, "# code-recritic is qg's own re-critic persona", "# --- Step 3.5 재비판 dispatch")
sub(f, (" plugins/quality-gates/agents/code-recritic.md", ""), (" code-recritic.md 는 읽기 셋 tools 포스처 검사 대상,\n", "\n"), ('    "$_SOB_REL/agents/code-recritic.md" \\\n', ""))
sub(Q+"test_artifact_critique_skill.sh", ("# read-only reviewer dispatch (Law 2)", "# reviewer dispatch"))

# ── sd ──
f = S+"test_brief_agents.sh"
cut(f, "  # AC4 — 쓰기·실행·위임 물리적 부재", "  grep -qE '^cost_class:")
cut(f, "# --- L : 격리 집합 등식 (N5)", "# --- IB : 주입 경계")
cut(f, "# Spec B T7 (+ T21의", "# 옛 두 agent 의 프롬프트", """# Spec B T7 — 브리핑 자리 agent 의 모델 표면(AC5 — model 키 부재) · 주입 경계 · 옛 agent 부재 락.
#
# PR3 Task 4 재조준(2026-09-10): 옛 brief-critic·brief-direction-reviewer 는
# 삭제됐다 — 그 둘이 지던 fidelity·direction 축은 공유 문서 리뷰 엔진의
# doc-critic·doc-recritic(엔진 **사본**, plugins/spec-distill/agents/)이 대신한다.
# 정본(shared/docreview/agents/)의 frontmatter 계약은 shared/tests/test_docreview_agents.sh 가,
# 사본이 정본과 바이트 단위로 같은지는 shared/tests/test_copy_of_contract.sh 가 각각 잰다.
#
""")
sub(f, ('no "에이전트 파일 부재: $a.md"; continue; }', 'no "에이전트 파일 부재: $a.md"; continue; }\n  ok "에이전트 파일 실재: $a.md"'),
    ("(양의 짝은 위 M) ---", "(양의 짝은 맨 위 파일 실재 확인) ---"), ("양의 짝은 위 M)", "양의 짝은 맨 위 파일 실재 확인)"))
f = S+"test_blind_spot_prober_frontmatter.sh"
cut(f, "# web 근거가 필요하므로", "# AC6: Output 스키마 키")
sub(f, ("blind-spot-prober 도구 표면(읽기 전용) + Output", "blind-spot-prober frontmatter + Output"))
f = S+"test_coverage_mapper_frontmatter.sh"
cut(f, "grep -qE '^tools: Read", "# AC7: 재목적화 Output")
cut(f, "# AC7 — coverage-mapper 도구 표면", "set -u -o", "# AC7 — coverage-mapper frontmatter + Output 스키마 존재 (predecessor 에이전트 승계).\n")
f = S+"test_steelman_builder_scope.sh"
cut(f, "# v0.21.0: allowedTools", "# name + verbatim-output")
sub(f, ("# V4/AC6 — steelman-builder is read-only (frontmatter tool scoping) + web-capable.", "# V4 — steelman-builder: model 키 없음 + verbatim 출력 계약."))
f = S+"test_research_agents_frontmatter.sh"
cut(f, '    t = d.get("tools")\n' if '    t = d.get("tools")\n' in rd(f) else 't = d.get("tools")\n', 'print("FM_OK")')
cut(f, "  for t in Write Edit", '  grep -qE "^[\\"\']?model')
dellines(f, '  grep -qxF "$tools_line"')
sub(f, ("조사 · 판정 agent 의 도구 표면(읽기 전용) · 입력 칸", "조사 · 판정 agent 의 frontmatter · 입력 칸"),
    ("인자: 레포 루트 · 기대 tools 값. PyYAML", "인자: 레포 루트. PyYAML"), ("(PyYAML 이 없어 tools 를 못 잰다)", "(PyYAML 이 없어 frontmatter 를 못 잰다)"),
    (" · [tools 줄] · [cost_class]", " · [cost_class]"), ('keys="$3" tools_line="${4:-tools: Read, Grep, Glob}" cost="${5:-low}"', 'keys="$3" cost="${4:-low}"'),
    ("# tools 는 실제 YAML 파서로 잰다 — 줄 모양을 흉내 낸 검사는 따옴표 키 · 빈 줄 뒤 이어쓰기 · 줄바꿈 변종으로 우회된다", "# frontmatter 는 실제 YAML 파서로 읽는다"),
    (' "$REPO_ROOT" "${tools_line#tools: }" 2>&1', ' "$REPO_ROOT" 2>&1'), ("비-LF 줄바꿈 없고 tools 집합이 기대와 같다", "비-LF 줄바꿈이 없다"))
sub(f, ('  "tools: Read, Grep, Glob, WebSearch, WebFetch" variable', '  variable'))
sub(f, ("WebSearch 쿼리와 WebFetch URL 에 레포 파일 내용 · 비밀값 · 환경 값 · 주문 원문 인용을 싣지 않는다", "레포 파일 내용 · 비밀값 · 환경 값 · 주문 원문 인용을 밖으로 보내지 않는다 — 검색어 · URL · 셸 명령 · MCP 도구 어느 길로도"))
f = S+"test_epic_conductor_skill.sh"
dellines(f, 'assert_eq "$(fm "$AG" | grep -E \'^tools:\'', 'assert_eq "$(fm "$AG" | grep -cE \'^(disallowedTools')
sub(f, ("# agent — 쓰기 도구 없음 · 역할 문장", "# agent — 역할 문장"))
sub(S+"test_conductor_dispatch_reference.sh", ("'쓰기 권한 없는 리뷰어(통합 리뷰어)'", "'| 통합 리뷰어 | 하위 agent |'"))
for f in ("test_distortion_devices.sh", "test_overdesign_rubric.sh", "test_raw_source_profiles.sh"):
    sub(S+f, ("분리(리뷰어의 읽기 전용 도구 제한 포함) ·", "분리 ·"))
sub(S+"test_parallel_recommend_docs.sh", ("NR>1&&/^tools:/{exit}", "NR>1&&/^color:/{exit}"))
t = rd(S+"test_handover_repairs.sh"); assert t.count("데이터 문장 · tools: 줄은") == 1 and t.count("tools: 줄 · 데이터 문장은") == 1
wr(S+"test_handover_repairs.sh", t.replace("데이터 문장 · tools: 줄은", "데이터 문장은").replace("tools: 줄 · 데이터 문장은", "데이터 문장은"))

# ── shared ──
f = "shared/tests/test_docreview_agents.sh"
dellines(f, "  assert_eq \"$(fm \"$f\" 'yaml.safe_load(t[4:t.find(chr(10)+\"---\"+chr(10),4)])[\"tools\"]')\"", '  assert_not_grep "$WFM" \'^disallowedTools:\'')
cut(f, "  # disallowedTools 는 tools: allowlist 와", '  assert_grep "$(sed -n')
cut(f, "  TS=\"$(python3 -c", "  WS=\"$(fm")
sub(f, ("계약 — 도구 표면(AC16, allowlist 단독) ·\n# recritic", "계약 —\n# recritic"),
    ("# 웹 사본 doc-critic-web — 도구 표면이 doc-critic 의 것 + WebSearch·WebFetch 뿐이고, 본문이 doc-critic\n# 과", "# 웹 사본 doc-critic-web — 본문이 doc-critic 과"),
    ('접근(`["tools"]` 등)', '접근(`["input_slots"]` 등)'),
    ("# 도구 표면은 doc-critic 의 것 ∪ {WebSearch, WebFetch} 로 **도출**해 집합 등식으로 잰다 — doc-critic\n# 쪽이 바뀌면 웹 사본도 따라야 한다. 본문은", "# 본문은"))
f = "shared/tests/test_variant_of_contract.sh"
sub(f, ('if lines[x].startswith("tools:"))\n    lines.insert(k + 1', 'if lines[x].startswith("color:"))\n    lines.insert(k + 1'),
    ('assert_eq "$(yaml_top "$f" tools)" "None" "V2c N1 재현 전제: $(basename "$f") — PyYAML 최상위에 tools 가 없다"', 'assert_eq "$(yaml_top "$f" color)" "None" "V2c N1 재현 전제: $(basename "$f") — PyYAML 최상위에 color 가 없다"'),
    ("한 줄로 바꾸고 tools 줄 뒤에\n# 들여쓴 닫는 따옴표를 둔다. YAML 은 tools 줄을", "한 줄로 바꾸고 color 줄 뒤에\n# 들여쓴 닫는 따옴표를 둔다. YAML 은 color 줄을"))

# ── 웹 끄기 스위치 ──
f = S+"test_web_kill_switch.sh"
cut(f, "# 목록에서도 사라져 GREEN이 난다). 기준은", "CHECK='", """# 목록에서도 사라져 GREEN이 난다). 도구 제한이 없어 agent 는 모두 웹에 닿을 수 있다. 그래서 기준은
# **스스로 멈추는 글이 없는가**이다 — 스위치를 스스로 본다는 문장도, 웹을 쓰지 않는다는 문장도 없는
# agent 는 전부 웹 agent 로 세고, 그것을 dispatch하는 skill 이 스위치를 확인해야 한다. agent 글에서
# 그 문장이 빠지면 웹 agent 가 하나 늘어 확인 없는 dispatch 로 걸린다.
""")
cut(f, 'web_agents="$(grep -lE', "# 웹 도구 agent를 dispatch하는 skill", """stops_itself() {
  grep -qF '환경 변수 `DEVBREW_SPEC_DISTILL_DISABLE_WEB` 을 본다' "$1" && return 0
  grep -qF '그 절이 없으면 웹을 쓰지 않는다' "$1" && ! grep -qx '## 웹 근거' "$1"
}
web_agents="$(for a in "$SD"/agents/*.md; do stops_itself "$a" || basename "$a" .md; done)"
assert_eq "$(echo $web_agents)" "blind-spot-prober coverage-mapper doc-critic-web open-researcher steelman-builder" \\
  "도출: 부르는 쪽이 스위치를 확인해야 하는 agent"
# 스위치 문장은 셸 · MCP 로 웹에 닿는 것까지 말한다 — 웹 도구만 말하면 curl 이 남는다.
for a in "$SD"/agents/*.md; do
  case " $(echo $web_agents) " in *" $(basename "$a" .md) "*) [ "$(basename "$a")" = coverage-mapper.md ] || continue ;; esac
  assert_file_grep "$a" '웹을 쓰지 않는다\. 셸이나 MCP 로 웹에 닿는 것도 마찬가지다\.' "$(basename "$a" .md): 웹을 끄면 셸 · MCP 로도 닿지 않는다"
done

""")
f = S+"test_reviewing_brief_skill.sh"
cut(f, "fm_tools() {", "grep -qxE 'web: true' <<<", """{ has "$(cat "$SD/agents/doc-critic.md")" '그 절이 없으면 웹을 쓰지 않는다' && ! grep -qx '## 웹 근거' "$SD/agents/doc-critic.md"; } \\
  && ok "웹(사실): doc-critic 은 웹을 쓰지 않는다 — 웹 없는 사본이라는 공시가 참이다" \\
  || no "웹(사실): doc-critic 이 웹을 쓰지 않는다는 글이 없다 — 「웹을 쓰지 않는 doc-critic」 공시가 거짓이 됐다"
grep -qx '## 웹 근거' "$SD/agents/doc-critic-web.md" \\
  && ok "웹(사실): doc-critic-web 에 웹 근거 절이 있다 — Claude 쪽 웹 공시가 참이다" \\
  || no "웹(사실): doc-critic-web 에 웹 근거 절이 없다 — 「Claude 쪽 웹」 공시가 거짓이 됐다"
has "$(cat "$SD/agents/doc-recritic.md")" '`web` 이 `false` 이거나 변수가 정확히 `1` 이면 웹을 쓰지 않는다' \\
  && ok "웹(사실): doc-recritic 이 프로필의 web 과 스위치를 스스로 본다" \\
  || no "웹(사실): doc-recritic 이 프로필의 web · 스위치를 본다는 글이 없다"
""")
for name, var, anchor in (("test_artifact_critic_frontmatter.sh", "A", None), ("test_artifact_adversarial_frontmatter.sh", "A", None), ("test_code_recritic_frontmatter.sh", "A", None), ("test_security_reviewer_persona.sh", "PERSONA", None)):
    t = rd(Q+name); i = t.rindex("\nfinish"); pat = "DEVBREW_QUALITY_GATES_DISABLE_WEB.*(MCP tools|웹을 쓰지 않는다.*MCP)"
    wr(Q+name, t[:i] + "\nassert_file_grep \"$%s\" '%s' \"웹 끄기 스위치를 스스로 보고, 셸 · MCP 로도 웹에 닿지 않는다\"" % (var, pat) + t[i:])
print("ok")
