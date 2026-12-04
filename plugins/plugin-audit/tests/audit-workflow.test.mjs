import { test } from 'node:test'
import assert from 'node:assert/strict'
import { runWorkflow, stubOneFinding, DEFAULT_PACK } from './_wf_harness.mjs'

const WF = 'plugins/plugin-audit/scripts/audit-workflow.js'

test('row 3 — d_verdicts.id enum is derived from pack candidate clues', async () => {
  // Generalized: the enum must reflect the seed-derived candidate_clues, not a static D1..D5.
  const args = {
    target: 'sample',
    evidencePack: {
      ...DEFAULT_PACK,
      candidate_clues: [
        { id: 'D1', axis: 1, claim: 'c1', file: 'a.md', line: 1 },
        { id: 'D2', axis: 1, claim: 'c2', file: 'b.md', line: 2 },
      ],
    },
    codexFindings: [],
  }
  const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
  // Both clues sit on axis 1, so axis 1's schema carries them (each axis judges only its own ids).
  const ax1 = calls.find((c) => c.opts.phase === '감사' && c.opts.label.startsWith('축1 '))
  const enumIds = ax1.opts.schema.properties.d_verdicts.items.properties.id.enum
  assert.deepEqual(enumIds, ['D1', 'D2'])
})

test('row 3b — empty candidate_clues omits the d_verdicts.id enum entirely (no enum:[])', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const idProp = captured['감사'].properties.d_verdicts.items.properties.id
  assert.equal(idProp.type, 'string')
  assert.ok(!('enum' in idProp), 'enum:[] matches nothing — the key must be omitted when no clues')
})

test('row 6 — findings.required includes reference_gap', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const required = captured['감사'].properties.findings.items.required
  assert.ok(required.includes('reference_gap'), 'reference_gap must be required')
})

test('row 14 — new_open_questions.axis is bounded 1..6', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const axis = captured['감사'].properties.new_open_questions.items.properties.axis
  assert.equal(axis.type, 'integer')
  assert.equal(axis.minimum, 1)
  assert.equal(axis.maximum, 6)
})

test('row 7 — REFUTE_SCHEMA does not require gate unconditionally', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const itemSchema = captured['검증'].properties.verdicts.items
  assert.ok(!itemSchema.required.includes('gate'),
    'gate must not be unconditionally required (survivors have no kill gate)')
  // 조건부 필수: verdict==refuted일 때만 gate 필수 (if/then)
  assert.ok(itemSchema.if && itemSchema.then,
    'gate should be conditionally required via if/then on verdict==refuted')
})

test('row 2 — AXIS① question renders the pack axis-1 candidate clues', async () => {
  // Generalized: axis-1 clues come from the pack (filtered by axis), not hardcoded D1·D2·D3·D4.
  const args = {
    target: 'sample',
    evidencePack: {
      ...DEFAULT_PACK,
      candidate_clues: [
        { id: 'D1', axis: 1, claim: 'AXIS1CLUEA', file: 'a.md', line: 1 },
        { id: 'D2', axis: 1, claim: 'AXIS1CLUEB', file: 'b.md', line: 2 },
        { id: 'D7', axis: 5, claim: 'AXIS5CLUE', file: 'c.md', line: 3 },
      ],
    },
    codexFindings: [],
  }
  const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
  const axis1 = calls.find((c) => c.opts.phase === '감사' && /축: 1/.test(c.prompt))
  // Isolate the axis-1-specific region (after the axis header) from the shared CONTRACT block,
  // so the assertion tests the per-axis injection, not the global clue list.
  const region = axis1.prompt.split('너의 축: 1')[1]
  assert.ok(/AXIS1CLUEA/.test(region) && /AXIS1CLUEB/.test(region),
    'axis-1 candidate clues must render into the axis-1 question')
  assert.ok(!/AXIS5CLUE/.test(region),
    'clues bound to other axes must not render into the axis-1 question')
})

test('lockstep — CONTRACT gap-scope triad and Gate E scope triad both reference plugins/<target>', async () => {
  // A divergence between the two scope definitions (e.g. Gate E hardcoded to another plugin)
  // must be caught: both are built from the same target + extra_scope.
  const target = 'wibble'
  const args = {
    target,
    evidencePack: { ...DEFAULT_PACK, extra_scope: ['docs/wibble-extra/**'] },
    codexFindings: [],
  }
  const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
  const contractPrompt = calls.find((c) => c.opts.phase === '감사').prompt
  const gateEPrompt = calls.find((c) => c.opts.phase === '검증').prompt
  assert.ok(contractPrompt.includes(`plugins/${target}`),
    'CONTRACT gap-scope triad must reference plugins/<target>')
  assert.ok(gateEPrompt.includes(`plugins/${target}`),
    'Gate E scope triad must reference plugins/<target> (lockstep with CONTRACT)')
  assert.ok(contractPrompt.includes('docs/wibble-extra/**'),
    'CONTRACT triad must include pack.extra_scope')
  assert.ok(gateEPrompt.includes('docs/wibble-extra/**'),
    'Gate E triad must include pack.extra_scope (lockstep with CONTRACT)')
})

test('row 4 — CONTRACT renders staleness facts, own-test result, precedent paths', async () => {
  const args = {
    target: 'sample',
    evidencePack: {
      ...DEFAULT_PACK,
      plugin_version: '1.7.2', file_count: 51, total_lines: 4879,
      staleness_facts: [
        { class: 'dangling doc-claim', quote: 'scripts/foo.sh', file: 'README.md', line: 12 },
      ],
      own_tests: { ran: true, total: 95, passed: 95, failed: 0 },
      precedent_paths: ['~/Downloads/reference/gstack/careful/bin/check-careful.sh'],
    },
    codexFindings: [],
  }
  const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
  const p = calls.find((c) => c.opts.phase === '감사').prompt
  assert.ok(/staleness|결정론.*사실|dangling doc-claim/.test(p), 'staleness facts must render')
  assert.ok(/README\.md:12|scripts\/foo\.sh/.test(p), 'staleness fact quote+file:line must render')
  assert.ok(/95\/95/.test(p), 'own-test numeric line must render')
  assert.ok(/check-careful\.sh/.test(p), 'precedent path must render')
})

test('WB1 — CONTRACT renders structure_facts/shape_gaps OBJECTS, not [object Object]', async () => {
  // 실제 producer는 OBJECT를 낸다 (check-plugin-structure.sh / check-shape-completeness.py).
  // 예전 bare `'  - ' + f` concat은 `[object Object]`를 배달했다 — REAL 오브젝트 shape를 주입해 봉쇄.
  const args = {
    target: 'sample',
    evidencePack: {
      ...DEFAULT_PACK,
      structure_facts: [{ validator: 'hook-linter.sh', target: 'x', fact: 'clean', verifier_ok: true }],
      shape_gaps: [{ requirement: 'plugin_json_fields', present: false, source_doc: 'CLAUDE.md' }],
    },
    codexFindings: [],
  }
  const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
  const p = calls.find((c) => c.opts.phase === '감사').prompt
  assert.ok(/hook-linter\.sh/.test(p), 'structure_fact.validator must render')
  assert.ok(/plugin_json_fields/.test(p), 'shape_gap.requirement must render')
  assert.ok(!/\[object Object\]/.test(p),
    'objects must be field-formatted, not stringified to [object Object]')
})

test('WB1b — shape_gaps 의 missing 이름이 있을 때만 리포트 근거에 실린다 (AC24)', async () => {
  const run = async (gap) => {
    const args = { target: 'sample', evidencePack: { ...DEFAULT_PACK, shape_gaps: [gap] }, codexFindings: [] }
    const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
    return calls.find((c) => c.opts.phase === '감사').prompt
  }
  const base = { requirement: 'switches_have_readers', present: false, source_doc: 'CLAUDE.md' }
  assert.ok(/switches_have_readers.*missing=DEVBREW_FX_DISABLE_A,DEVBREW_FX_DISABLE_B/.test(
    await run({ ...base, missing: ['DEVBREW_FX_DISABLE_A', 'DEVBREW_FX_DISABLE_B'] })), 'missing names must render')
  assert.ok(!/missing=/.test(await run({ ...base, present: true })), 'no missing= when the field is absent')
})

test('WB3 — own_tests consumer reads the REAL contract shape (no undefined / null/null)', async () => {
  // producer(run-own-tests.sh)의 실제 shape: {ran, passed, total, forced_downgrade, why}.
  // passed/total은 현재 항상 null이고 .failed/.framework는 존재하지 않는다. 예전 소비자는
  // `null/null 통과, 실패 undefined건`을 렌더했다 — REAL shape로 graceful-null 소비를 봉쇄.
  const args = {
    target: 'sample',
    evidencePack: {
      ...DEFAULT_PACK,
      own_tests: { ran: true, passed: null, total: null, forced_downgrade: false, why: null },
    },
    codexFindings: [],
  }
  const { calls } = await runWorkflow(WF, { args, stubAgent: stubOneFinding() })
  const p = calls.find((c) => c.opts.phase === '감사').prompt
  assert.ok(!/undefined/.test(p), 'no undefined from never-produced own_tests fields')
  assert.ok(!/null\/null/.test(p), 'no null/null numeric render when passed/total are null')
  assert.ok(/자체 테스트: 샌드박스에서 실행됨/.test(p),
    'ran-but-uncounted own_tests must still render a signal line')
})

test('row 4b — CONTRACT degrades loudly when staleness/own-test absent', async () => {
  const { calls } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const p = calls.find((c) => c.opts.phase === '감사').prompt
  // 기본 pack엔 staleness_facts/own_tests 없음 → "미실행/없음" 류 명시 (조용히 빠지지 않음).
  // 헤더는 무조건 방출되므로 body-unique fallback 리터럴로 assert (헤더-satisfiable 회피).
  assert.ok(/없음을 사실로 받는다/.test(p), 'empty staleness → loud fallback line')
  assert.ok(/자체 테스트 미실행/.test(p), 'absent own_tests → loud fallback line')
  assert.ok(/선례 코퍼스 부재/.test(p), 'absent precedent → loud fallback line')
})

test('row 5a — SUGGESTION survivor outside deepPool has deep_verified === null (not undefined)', async () => {
  // stubOneFinding()의 기본 '검증' 응답({ verdicts: [] })은 "판정 누락" 병합-분기(!v, 이미
  // deep_verified:null을 세움)를 타 버려 이 테스트가 겨냥해야 할 "plain else"(축 refuter가
  // 살아서 명시적으로 안 죽인 생존자) 분기를 exercise하지 못한다 — 커스텀 stub으로
  // 명시적 non-refuted verdict('survives')를 줘서 정확한 분기를 겨냥한다.
  // (Task 28: 옛 MEDIUM → SUGGESTION — deepPool 밖이라는 의미는 그대로 보존)
  const stub = async (prompt, o) => {
    if (o.phase === '감사') {
      return {
        findings: [{
          id: 'A1-1', axis: 1, title: 't', user_harm: 'h', recommendation: 'r',
          counter_argument: 'c', evidence: [{ file: 'f', line: 1, quote: 'q' }],
          severity: 'SUGGESTION', fix_cost: 'S', fix_cost_rationale: 'x', reference_gap: 'none',
        }],
        d_verdicts: [], oq_answers: [], new_open_questions: [],
      }
    }
    if (o.phase === '검증') return { verdicts: [{ finding_id: 'A1-1', verdict: 'survives', reason: 'ok' }] }
    return { verdicts: [] }
  }
  const { result } = await runWorkflow(WF, { stubAgent: stub })
  const f = result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.status, 'reported')
  assert.notEqual(f.unverified, true, 'genuinely axis-verified survivor must not be unverified')
  assert.strictEqual(f.deep_verified, null, 'must be explicit null, not undefined')
})

test('row 5b — refuter-dead-axis IMPORTANT is not labeled deep_verified:true by lenses alone', async () => {
  // 축 refuter가 죽는다 (검증 phase에서 null 반환). IMPORTANT finding은 unverified가 되고,
  // 심층 2렌즈가 refute하지 않아도 true 라벨을 받으면 안 된다.
  // (Task 28: 옛 HIGH → IMPORTANT — deepPool 안이라는 의미는 그대로 보존)
  const stub = async (prompt, o) => {
    if (o.phase === '감사') {
      return {
        findings: [{
          id: 'A1-1', axis: 1, title: 't', user_harm: 'h', recommendation: 'r',
          counter_argument: 'c', evidence: [{ file: 'f', line: 1, quote: 'q' }],
          severity: 'IMPORTANT', fix_cost: 'S', fix_cost_rationale: 'x', reference_gap: 'none',
        }],
        d_verdicts: [], oq_answers: [], new_open_questions: [],
      }
    }
    if (o.phase === '검증') return null           // ← refuter dies
    if (o.phase === '심층검증') return { finding_id: 'A1-1', refuted: false, reason: 'ok' }
    return { verdicts: [] }
  }
  const { result } = await runWorkflow(WF, { stubAgent: stub })
  const f = result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.status, 'reported')
  assert.equal(f.unverified, true, 'refuter death → unverified')
  assert.notEqual(f.deep_verified, true, 'must NOT be labeled true from deep lenses alone')
})

test('row 5 regression — normal surviving IMPORTANT still gets deep_verified:true', async () => {
  // stubOneFinding('IMPORTANT')를 문자로 그대로 쓰면 그 기본 '검증' 응답({ verdicts: [] })이 "판정
  // 누락"(!v) 분기를 타 unverified:true를 세워버려 — 가드가 진짜 "정상 생존"과 "축 검증
  // 누락"을 구분하는지가 아니라 우연히 같은 필드에 걸려 통과하는 위장 그린이 된다. 커스텀
  // stub으로 축 refuter가 명시적으로 생존시킨('survives') 진짜 정상 케이스를 만든다.
  const stub = async (prompt, o) => {
    if (o.phase === '감사') {
      return {
        findings: [{
          id: 'A1-1', axis: 1, title: 't', user_harm: 'h', recommendation: 'r',
          counter_argument: 'c', evidence: [{ file: 'f', line: 1, quote: 'q' }],
          severity: 'IMPORTANT', fix_cost: 'S', fix_cost_rationale: 'x', reference_gap: 'none',
        }],
        d_verdicts: [], oq_answers: [], new_open_questions: [],
      }
    }
    if (o.phase === '검증') return { verdicts: [{ finding_id: 'A1-1', verdict: 'survives', reason: 'ok' }] }
    if (o.phase === '심층검증') return { finding_id: 'A1-1', refuted: false, reason: 'ok' }
    return { verdicts: [] }
  }
  const { result } = await runWorkflow(WF, { stubAgent: stub })
  const f = result.findings.find((x) => x.id === 'A1-1')
  assert.notEqual(f.unverified, true, 'genuinely axis-verified survivor must not be unverified')
  assert.equal(f.deep_verified, true)
})

// codex 갈래의 «판정 누락» 회계. claude 갈래(:558)와 구조가 같은 두 갈래 중 하나만
// 침묵했던 것이 원 결함이므로, 한쪽만 잠그면 정확히 같은 방식으로 재발한다.
const CODEX_FINDING = {
  id: 'CX-1', axis: 2, title: 'ct', user_harm: 'ch', recommendation: 'cr',
  counter_argument: 'cc', evidence: [{ file: 'cf', line: 9, quote: 'cq' }],
  severity: 'IMPORTANT', fix_cost: 'S', fix_cost_rationale: 'x', reference_gap: 'none',
}

// codex 갈래만 살리는 stub — 감사 축은 발견 0건이라 축 refuter 가 아예 호출되지
// 않는다(:509 조기 반환). 그래서 degraded_events 에 남는 것은 codex 갈래의 것뿐이다.
const codexOnlyStub = (mergeVerdicts) => async (prompt, o) => {
  if (o.phase === '감사') return { findings: [], d_verdicts: [], oq_answers: [], new_open_questions: [] }
  if (o.phase === '병합') return { verdicts: mergeVerdicts }
  if (o.phase === '심층검증') return { finding_id: 'CX-1', refuted: false, reason: 'ok' }
  return { verdicts: [] }
}

const missedVerdictEvents = (result) =>
  result.degraded_events.filter((e) => /CX-1/.test(e.what) && /판정을 누락/.test(e.what))

// 축(claude) 갈래의 같은 사건. codex 쪽과 «구조가 같은 두 갈래»라, 한쪽만 잠그면
// 원 결함이 정확히 같은 방식으로 다른 갈래에서 재발한다.
const axisMissedVerdictEvents = (result) =>
  result.degraded_events.filter((e) => /A1-1/.test(e.what) && /판정을 누락/.test(e.what))

test('결함 #9 — codex 갈래에서 refuter 가 판정을 누락하면 degradedEvents 에 쌓인다', async () => {
  const args = { target: 'sample', evidencePack: DEFAULT_PACK, codexFindings: [CODEX_FINDING] }
  // refuter 는 응답했지만 CX-1 에 대한 verdict 가 없다. 침묵은 판정이 아니다.
  const { result } = await runWorkflow(WF, { args, stubAgent: codexOnlyStub([]) })

  const f = result.findings.find((x) => x.id === 'CX-1')
  assert.equal(f.source, 'codex')
  assert.equal(f.unverified, true, '판정 누락 → unverified')
  assert.equal(missedVerdictEvents(result).length, 1,
    'codex 갈래의 판정 누락이 degraded_events 로 공시돼야 한다 — ' +
    '세지 않고 버리면 미검증 발견이 검증된 것으로 읽힌다')
})

test('결함 #9 양성 짝 — refuter 가 판정하면 그 공시는 나오지 않는다', async () => {
  // 항상 켜지는 공시는 공시가 아니다. 위 단언이 «판정 누락»을 재는지, 아니면
  // codexFindings 가 있기만 하면 켜지는지를 이 짝이 가른다.
  const args = { target: 'sample', evidencePack: DEFAULT_PACK, codexFindings: [CODEX_FINDING] }
  const verdicts = [{ finding_id: 'CX-1', verdict: 'survives', reason: 'ok' }]
  const { result } = await runWorkflow(WF, { args, stubAgent: codexOnlyStub(verdicts) })

  const f = result.findings.find((x) => x.id === 'CX-1')
  assert.notEqual(f.unverified, true, '판정을 받은 finding 은 unverified 가 아니다')
  assert.equal(missedVerdictEvents(result).length, 0)
})

test('결함 #9 대칭 절반 — 축 갈래에서 refuter 가 판정을 누락하면 degradedEvents 에 쌓인다', async () => {
  // stubOneFinding() 의 '검증' 응답은 { verdicts: [] } 라 A1-1 에 대한 판정이 없다 —
  // 그것이 축 갈래의 «판정 누락» 분기다. codex 쪽과 대칭인 자리이고, 이 단언이
  // 없으면 그 push 를 지워도 스위트가 조용하다(실측).
  const { result } = await runWorkflow(WF, { stubAgent: stubOneFinding() })

  // 축 수를 리터럴로 박지 않는다 — 스텁이 축마다 같은 finding 을 내므로 그 수는
  // 축 개수를 따라 움직인다. 계약은 «미검증 finding 마다 정확히 하나의 공시» 다.
  const unverified = result.findings.filter((x) => x.id === 'A1-1' && x.unverified === true)
  assert.ok(unverified.length > 0, '판정 누락 케이스가 실제로 만들어졌다 — 전제 확인')
  assert.equal(axisMissedVerdictEvents(result).length, unverified.length,
    '축 갈래의 판정 누락도 degraded_events 로 공시돼야 한다 — ' +
    '한쪽 갈래만 잠그면 원 결함이 다른 갈래에서 그대로 재발한다')
})

test('결함 #9 대칭 절반 양성 짝 — 축 refuter 가 판정하면 그 공시는 나오지 않는다', async () => {
  // 항상 켜지는 공시는 공시가 아니다. 위 단언이 «판정 누락»을 재는지, 아니면
  // 축 finding 이 있기만 하면 켜지는지를 이 짝이 가른다.
  const stub = async (prompt, o) => {
    if (o.phase === '감사') {
      return {
        findings: [{
          id: 'A1-1', axis: 1, title: 't', user_harm: 'h', recommendation: 'r',
          counter_argument: 'c', evidence: [{ file: 'f', line: 1, quote: 'q' }],
          severity: 'IMPORTANT', fix_cost: 'S', fix_cost_rationale: 'x', reference_gap: 'none',
        }],
        d_verdicts: [], oq_answers: [], new_open_questions: [],
      }
    }
    if (o.phase === '검증') return { verdicts: [{ finding_id: 'A1-1', verdict: 'survives', reason: 'ok' }] }
    if (o.phase === '심층검증') return { finding_id: 'A1-1', refuted: false, reason: 'ok' }
    return { verdicts: [] }
  }
  const { result } = await runWorkflow(WF, { stubAgent: stub })

  const f = result.findings.find((x) => x.id === 'A1-1')
  assert.notEqual(f.unverified, true, '판정을 받은 finding 은 unverified 가 아니다')
  assert.equal(axisMissedVerdictEvents(result).length, 0)
})

test('axisSchema findings 에 plain 이 선택 속성으로 있다', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const items = captured['감사'].properties.findings.items
  assert.equal(items.properties.plain.type, 'string')
  assert.ok(items.properties.plain.description.includes('first-time reader'))
  assert.ok(!items.required.includes('plain'), 'plain 은 required 가 아니다 — 칸이 없는 지적도 산다')
})

test('감사자가 쓴 plain 이 Workflow 결과의 finding 에 그대로 남는다', async () => {
  const { result } = await runWorkflow(WF, { stubAgent: stubOneFinding('IMPORTANT', { plain: '쉬운 한 문장' }) })
  const f = result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.plain, '쉬운 한 문장')
})

test('REFUTE_SCHEMA verdict enum includes uncertain', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const item = captured['검증'].properties.verdicts.items
  const en = item.properties.verdict.enum
  for (const v of ['refuted', 'survives', 'uncertain']) assert.ok(en.includes(v), v)
  assert.equal(item.if.properties.verdict.const, 'refuted')
  assert.deepEqual(item.then.required, ['gate'])
})

function axisVerdictStub(verdict) {
  const base = stubOneFinding('SUGGESTION')
  return async (prompt, o) => {
    if (o.phase === '검증') return { verdicts: [verdict] }
    return base(prompt, o)
  }
}

test('uncertain verdict keeps the finding off the list but marked', async () => {
  const { result } = await runWorkflow(WF, {
    stubAgent: axisVerdictStub({ finding_id: 'A1-1', verdict: 'uncertain', reason: '근거 줄을 못 찾음' }),
  })
  const f = result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.status, 'refuted')
  assert.equal(f.refutation.uncertain, true)
  assert.equal(f.refutation.stage, 'axis')
  const { result: r2 } = await runWorkflow(WF, {
    stubAgent: axisVerdictStub({ finding_id: 'A1-1', verdict: 'refuted', gate: 'A', reason: '틀림' }),
  })
  const g = r2.findings.find((x) => x.id === 'A1-1')
  assert.equal(g.status, 'refuted')
  assert.equal(g.refutation.uncertain, false)
})

test('deep kill by uncertain votes is marked uncertain', async () => {
  const mk = (flags) => {
    const base = stubOneFinding('IMPORTANT')
    let i = 0
    return async (prompt, o) => {
      if (o.phase === '검증') return { verdicts: [{ finding_id: 'A1-1', verdict: 'survives', reason: 'ok' }] }
      if (o.phase === '심층검증') return { finding_id: 'A1-1', refuted: true, reason: 'r', ...flags[i++ % flags.length] }
      return base(prompt, o)
    }
  }
  const both = await runWorkflow(WF, { stubAgent: mk([{ uncertain: true }, { uncertain: true }]) })
  const f = both.result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.refutation.stage, 'deep')
  assert.equal(f.refutation.uncertain, true)
  const one = await runWorkflow(WF, { stubAgent: mk([{ uncertain: true }, {}]) })
  const g = one.result.findings.find((x) => x.id === 'A1-1')
  assert.equal(g.refutation.stage, 'deep')
  assert.equal(g.refutation.uncertain, false)
})

test('refute prompt no longer says refute when unsure', async () => {
  const { calls } = await runWorkflow(WF, {
    stubAgent: async (prompt, o) => {
      if (o.phase === '검증') return { verdicts: [{ finding_id: 'A1-1', verdict: 'survives', reason: 'ok' }] }
      return stubOneFinding('IMPORTANT')(prompt, o)
    },
  })
  const rp = calls.find((c) => c.opts.phase === '검증').prompt
  assert.ok(!rp.includes('확신이 없으면 `refuted`다'))
  assert.ok(rp.includes('uncertain'))
  const dp = calls.find((c) => c.opts.phase === '심층검증').prompt
  assert.ok(!dp.includes('확신이 없으면 refute하라'))
  assert.ok(dp.includes('uncertain: true'))
})

test('CONTRACT discloses staleness exclusion counts', async () => {
  const pack = { ...DEFAULT_PACK, staleness_excluded: { fence_lines: 7, placeholder_or_url: 2, generation_target: 1 } }
  const { calls } = await runWorkflow(WF, {
    stubAgent: stubOneFinding(),
    args: { target: 'sample', evidencePack: pack, codexFindings: [] },
  })
  const p = calls.find((c) => c.opts.phase === '감사').prompt
  assert.ok(p.includes('코드 펜스 안 7줄'))
  assert.ok(p.includes('자리표시자·URL 때문에 건너뛴 후보 2건'))
  assert.ok(p.includes('생성 대상 경로 1개'))
  const { calls: c2 } = await runWorkflow(WF, { stubAgent: stubOneFinding() })
  const q = c2.find((c) => c.opts.phase === '감사').prompt
  assert.ok(q.includes('뺀 개수를 받지 못했다 — 셀 수 없음'))
  assert.ok(!q.includes('코드 펜스 안 '))
})

test('CONTRACT says 셀 수 없음 when staleness_excluded lacks a count', async () => {
  const pack = { ...DEFAULT_PACK, staleness_excluded: { fence_lines: 3 } }
  const { calls } = await runWorkflow(WF, {
    stubAgent: stubOneFinding(),
    args: { target: 'sample', evidencePack: pack, codexFindings: [] },
  })
  const p = calls.find((c) => c.opts.phase === '감사').prompt
  assert.ok(p.includes('뺀 개수를 받지 못했다 — 셀 수 없음'))
  assert.ok(!p.includes('코드 펜스 안 3줄'))
  assert.ok(!p.includes('undefined'))
})

const argsWithAxes = (axes) => {
  const a = { target: 'sample', evidencePack: DEFAULT_PACK, codexFindings: [] }
  if (axes !== undefined) a.axes = axes
  return a
}
const auditCalls = (calls) => calls.filter((c) => c.opts.phase === '감사')

test('axes default runs all six', async () => {
  const { result, calls } = await runWorkflow(WF, { args: argsWithAxes(undefined), stubAgent: stubOneFinding() })
  assert.equal(auditCalls(calls).length, 6)
  assert.deepEqual(result.axes_run, [1, 2, 3, 4, 5, 6])
})

test('axes [1,6] runs exactly those', async () => {
  const { result, calls } = await runWorkflow(WF, { args: argsWithAxes([1, 6]), stubAgent: stubOneFinding() })
  const ac = auditCalls(calls)
  assert.equal(ac.length, 2)
  assert.ok(ac[0].opts.label.startsWith('축1 '), ac[0].opts.label)
  assert.ok(ac[1].opts.label.startsWith('축6 '), ac[1].opts.label)
  assert.deepEqual(result.axes_run, [1, 6])
  // The real Workflow tool hands args over as a JSON string.
  const { result: r2, calls: c2 } = await runWorkflow(WF, {
    args: JSON.stringify(argsWithAxes([1, 6])), stubAgent: stubOneFinding(),
  })
  assert.deepEqual(auditCalls(c2).map((c) => c.opts.label.slice(0, 3)), ['축1 ', '축6 '])
  assert.deepEqual(r2.axes_run, [1, 6])
})

test('bad axes throw before any dispatch', async () => {
  for (const bad of [[0], [7], ['3'], [1, 1], [], 3, null, [1.5]]) {
    const calls = []
    await assert.rejects(
      runWorkflow(WF, { args: argsWithAxes(bad), stubAgent: stubOneFinding(), calls }),
      (e) => e instanceof Error && e.message.startsWith('[plugin-audit] 축 선택이 잘못됐다 — '),
      JSON.stringify(bad),
    )
    assert.equal(calls.length, 0, 'dispatch before the axes check: ' + JSON.stringify(bad))
    const strCalls = []
    await assert.rejects(
      runWorkflow(WF, { args: JSON.stringify(argsWithAxes(bad)), stubAgent: stubOneFinding(), calls: strCalls }),
      (e) => e instanceof Error && e.message.startsWith('[plugin-audit] 축 선택이 잘못됐다 — '),
      'string args ' + JSON.stringify(bad),
    )
    assert.equal(strCalls.length, 0, 'string args dispatch before the axes check: ' + JSON.stringify(bad))
  }
})

test('assigned_axis is the id → axis map the question blocks used', async () => {
  const pack = {
    ...DEFAULT_PACK,
    candidate_clues: [
      { id: 'D1', axis: 1, claim: 'c', file: 'a', line: 1 },
      { id: 'D2', axis: 2, claim: 'c', file: 'a', line: 2 },
      { id: 'D6', axis: 6, claim: 'c', file: 'a', line: 3 },
    ],
    open_questions: [
      { id: 'OQ1', axis: 1, question: 'q' },
      { id: 'OQ2', axis: 2, question: 'q' },
      { id: 'OQ6', axis: 6, question: 'q' },
      { id: 'OQ9', axis: null, question: 'q' },
    ],
  }
  const { result, calls } = await runWorkflow(WF, {
    args: { target: 'sample', evidencePack: pack, codexFindings: [], axes: [1, 6] },
    stubAgent: stubOneFinding(),
  })
  assert.deepEqual(result.assigned_axis, { D1: 1, D2: 2, D6: 6, OQ1: 1, OQ2: 2, OQ6: 6 })
  assert.deepEqual(result.axes_run, [1, 6])
  // the map matches what the dispatched question blocks carried
  const ax6 = auditCalls(calls).find((c) => c.opts.label.startsWith('축6 ')).prompt.split('너의 축: 6')[1]
  assert.ok(ax6.includes('D6: c') && ax6.includes('OQ6: q'))
  assert.ok(!ax6.includes('D2: c'))
})

test('each axis schema enums only its own clue / question ids', async () => {
  const pack = {
    ...DEFAULT_PACK,
    candidate_clues: [
      { id: 'D1', axis: 1, claim: 'c', file: 'a', line: 1 },
      { id: 'D4', axis: 4, claim: 'c', file: 'a', line: 4 },
    ],
    open_questions: [
      { id: 'OQ1', axis: 1, question: 'q' },
      { id: 'OQ4', axis: 4, question: 'q' },
    ],
  }
  const { calls } = await runWorkflow(WF, {
    args: { target: 'sample', evidencePack: pack, codexFindings: [] },
    stubAgent: stubOneFinding(),
  })
  const schemaOf = (n) => auditCalls(calls).find((c) => c.opts.label.startsWith('축' + n + ' ')).opts.schema
  const ids = (s) => [s.properties.d_verdicts.items.properties.id, s.properties.oq_answers.items.properties.id]
  const [d1, o1] = ids(schemaOf(1))
  assert.deepEqual(d1.enum, ['D1'])
  assert.deepEqual(o1.enum, ['OQ1'])
  const [d4, o4] = ids(schemaOf(4))
  assert.deepEqual(d4.enum, ['D4'])
  assert.deepEqual(o4.enum, ['OQ4'])
  // an axis with no ids of its own keeps a valid schema: the enum is omitted, never enum: []
  for (const p of ids(schemaOf(3))) {
    assert.equal(p.type, 'string')
    assert.ok(!('enum' in p), JSON.stringify(p))
  }
})

// Axis 3 has no ids of its own, so its schema has no id enum and it can name another axis's clue.
const crossAxisPack = {
  ...DEFAULT_PACK,
  candidate_clues: [
    { id: 'D1', axis: 1, claim: 'c', file: 'a', line: 1 },
    { id: 'D4', axis: 4, claim: 'c', file: 'a', line: 4 },
  ],
  open_questions: [{ id: 'OQ4', axis: 4, question: 'q' }],
}
const crossAxisStub = async (prompt, o) => {
  if (o.phase !== '감사') return { verdicts: [] }
  const v = (id) => ({ id, verdict: 'confirmed', reason: 'r' })
  if (o.label.startsWith('축1 ')) {
    return { findings: [], d_verdicts: [v('D1')], oq_answers: [], new_open_questions: [] }
  }
  if (o.label.startsWith('축3 ')) {
    return {
      findings: [], d_verdicts: [v('D4'), v('D9')],
      oq_answers: [{ id: 'OQ4', reason: 'r', answer: 'a' }], new_open_questions: [],
    }
  }
  return { findings: [], d_verdicts: [], oq_answers: [], new_open_questions: [] }
}

test("a verdict for another axis's id is dropped and disclosed", async () => {
  const { result } = await runWorkflow(WF, {
    args: { target: 'sample', evidencePack: crossAxisPack, codexFindings: [], axes: [1, 3] },
    stubAgent: crossAxisStub,
  })
  // D4 / OQ4 belong to axis 4, which did not run — axis 3's verdicts for them do not count
  assert.deepEqual(result.d_verdicts.map((x) => x.id), ['D1', 'D9'])
  assert.deepEqual(result.oq_answers, [])
  for (const id of ['D4', 'OQ4']) {
    const ev = result.degraded_events.filter((e) => e.what.includes(id))
    assert.equal(ev.length, 1, id + ': ' + JSON.stringify(result.degraded_events))
    assert.ok(ev[0].what.includes('축3') && ev[0].what.includes('축4'), ev[0].what)
    assert.ok(typeof ev[0].why === 'string' && ev[0].why.length > 0)
  }
  // positive pair — own-id (D1) and unmapped fresh-id (D9) verdicts are kept and not disclosed
  for (const id of ['D1', 'D9']) {
    assert.ok(!result.degraded_events.some((e) => e.what.includes(id)), id)
  }
  // the owning axis's own verdict is kept when it runs
  const { result: r2 } = await runWorkflow(WF, {
    args: { target: 'sample', evidencePack: crossAxisPack, codexFindings: [], axes: [1, 4] },
    stubAgent: async (prompt, o) => {
      if (o.phase === '감사' && o.label.startsWith('축4 ')) {
        return {
          findings: [], d_verdicts: [{ id: 'D4', verdict: 'confirmed', reason: 'r' }],
          oq_answers: [{ id: 'OQ4', reason: 'r', answer: 'a' }], new_open_questions: [],
        }
      }
      return crossAxisStub(prompt, o)
    },
  })
  assert.deepEqual(r2.d_verdicts.map((x) => x.id), ['D1', 'D4'])
  assert.deepEqual(r2.oq_answers.map((x) => x.id), ['OQ4'])
  assert.deepEqual(r2.degraded_events, [])
})

test("CONTRACT tells each axis not to judge other axes' clues", async () => {
  const { calls } = await runWorkflow(WF, {
    args: { target: 'sample', evidencePack: crossAxisPack, codexFindings: [], axes: [3] },
    stubAgent: crossAxisStub,
  })
  const contract = auditCalls(calls)[0].prompt.split('너의 축: 3')[0]
  const clueSection = contract.split('## 후보 단서 (검증하라, 전제하지 마라)')[1].split('## Evidence Pack')[0]
  assert.ok(clueSection.includes('D4 (축4)'), 'all clues stay listed for context')
  assert.ok(clueSection.includes('다른 축의 단서는 맥락'), clueSection)
  assert.ok(clueSection.includes('`d_verdicts`'), clueSection)
  // with no clues the fresh-discovery line stays as is, without the other-axis sentence
  const { calls: c0 } = await runWorkflow(WF, { args: argsWithAxes([3]), stubAgent: stubOneFinding() })
  const empty = auditCalls(c0)[0].prompt.split('## 후보 단서 (검증하라, 전제하지 마라)')[1].split('## Evidence Pack')[0]
  assert.ok(empty.includes('후보 단서 없음 — fresh discovery'))
  assert.ok(!empty.includes('다른 축의 단서는 맥락'))
})

test('axes without 6 — axis 2 schema drops pending', async () => {
  const stEnums = (schema) => [
    schema.properties.findings.items.properties.steelman_condition.enum,
    schema.properties.oq_answers.items.properties.steelman_condition.enum,
  ]
  const axis2 = (calls) => auditCalls(calls).find((c) => c.opts.label.startsWith('축2 '))
  const SENT = '축⑥은 이번 감사에서 돌지 않는다'

  const { calls } = await runWorkflow(WF, { args: argsWithAxes([2]), stubAgent: stubOneFinding() })
  const a = axis2(calls)
  for (const en of stEnums(a.opts.schema)) {
    assert.ok(!en.includes('pending'), JSON.stringify(en))
    assert.ok(en.includes('none'))
  }
  assert.ok(a.prompt.includes(SENT))
  assert.ok(!a.prompt.includes('orchestrator가 축⑥의 판정으로 해소한다'))

  const { calls: c2 } = await runWorkflow(WF, { args: argsWithAxes([2, 6]), stubAgent: stubOneFinding() })
  const b = axis2(c2)
  for (const en of stEnums(b.opts.schema)) assert.ok(en.includes('pending'), JSON.stringify(en))
  assert.ok(!b.prompt.includes(SENT))
  assert.ok(b.prompt.includes('orchestrator가 축⑥의 판정으로 해소한다'))
})

test('deep verify has no cap', async () => {
  const ids = Array.from({ length: 12 }, (_, i) => 'A1-' + (i + 1))
  const stub = async (prompt, o) => {
    if (o.phase === '감사') {
      const mine = o.label.startsWith('축1 ')
      return {
        findings: mine ? ids.map((id, i) => ({
          id, axis: 1, title: 't' + id, user_harm: 'h', recommendation: 'r',
          counter_argument: 'c', evidence: [{ file: 'f', line: i + 1, quote: 'q' }],
          severity: 'IMPORTANT', fix_cost: 'S', fix_cost_rationale: 'x', reference_gap: 'none',
        })) : [],
        d_verdicts: [], oq_answers: [], new_open_questions: [],
      }
    }
    if (o.phase === '검증') return { verdicts: ids.map((id) => ({ finding_id: id, verdict: 'survives', reason: 'ok' })) }
    if (o.phase === '심층검증') return { finding_id: o.label.split(':').pop(), refuted: false, reason: 'ok' }
    return { verdicts: [] }
  }
  const { result, calls } = await runWorkflow(WF, { stubAgent: stub })
  assert.equal(calls.filter((c) => c.opts.phase === '심층검증').length, 24)
  for (const id of ids) {
    const f = result.findings.find((x) => x.id === id)
    assert.notEqual(f.deep_verified, false, id)
    assert.equal(f.deep_verified, true, id)
  }
})

test('no DEEP_CAP in source', async () => {
  const fs = await import('node:fs')
  const path = await import('node:path')
  const { fileURLToPath } = await import('node:url')
  const here = path.dirname(fileURLToPath(import.meta.url))
  const src = fs.readFileSync(path.join(here, '..', 'scripts', 'audit-workflow.js'), 'utf8')
  for (const tok of ['DEEP_CAP', '캡 8', '6축']) assert.ok(!src.includes(tok), tok)
  assert.ok(src.includes('상한 없음'), 'positive pair — the no-cap wording is present')
})

// 축 3 질문이 훅 kill switch 를 요구하지 않는다 — 기능 끄기 변수만 묻는다.
// AXES 는 export 가 없어 소스 텍스트의 축 3 창(`n: 3,` 부터 `n: 4,` 앞)을 읽는다.
test('axis 3 question asks for the per-feature switch, not the hook kill switch', async () => {
  const fs = await import('node:fs')
  const path = await import('node:path')
  const { fileURLToPath } = await import('node:url')
  const here = path.dirname(fileURLToPath(import.meta.url))
  const src = fs.readFileSync(path.join(here, '..', 'scripts', 'audit-workflow.js'), 'utf8')
  const a = src.search(/^[ \t]*n: 3,/m)
  const b = src.search(/^[ \t]*n: 4,/m)
  assert.ok(a >= 0 && b > a, 'axis 3 window must exist')
  const win = src.slice(a, b)
  assert.ok(win.includes('kill switch'), 'positive pair — the switch item is still there')
  assert.ok(win.includes('무엇을 막는가'), 'axis 3 keeps its original question')
  assert.ok(win.includes('systemMessage'), 'axis 3 names the human channel by name')
  assert.ok(win.includes('도착했는지 확인하는 자리'), 'axis 3 asks where a passed value is checked for arrival')
  assert.ok(win.includes('DEVBREW_<PLUGIN>_DISABLE_<기능>'), 'asks for the per-feature switch')
  assert.ok(!win.includes('DEVBREW_<PLUGIN>_DISABLE`'), 'no whole-plugin disable name')
  assert.ok(!win.includes('DEVBREW_SKIP_HOOKS'), 'no hook skip name')
  const nAx = (src.match(/^[ \t]*n: \d+,/gm) || []).length
  assert.equal(nAx, 6, 'AXES has six elements — adding or removing an axis is not this test')
})

// 심층검증의 «모르겠다» 한 표가 통과로 세지면 안 된다 — DEEP_SCHEMA 가 {refuted:false, uncertain:true}
// 를 허용하던 자리. 코드가 기본 verdict(refuted)를 강제한다.
const deepFlagStub = (votes) => {
  const base = stubOneFinding('IMPORTANT')
  let i = 0
  return async (prompt, o) => {
    if (o.phase === '검증') return { verdicts: [{ finding_id: 'A1-1', verdict: 'survives', reason: 'ok' }] }
    if (o.phase === '심층검증') return { finding_id: 'A1-1', reason: 'r', ...votes[i++ % votes.length] }
    return base(prompt, o)
  }
}

test('deep unsure vote with refuted:false still counts as a refute', async () => {
  const both = await runWorkflow(WF, {
    stubAgent: deepFlagStub([{ refuted: false, uncertain: true }, { refuted: false, uncertain: true }]),
  })
  const f = both.result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.status, 'refuted')
  assert.equal(f.refutation.stage, 'deep')
  assert.equal(f.refutation.uncertain, true)
  assert.notEqual(f.deep_verified, true)
  const one = await runWorkflow(WF, {
    stubAgent: deepFlagStub([{ refuted: false, uncertain: true }, { refuted: false }]),
  })
  const g = one.result.findings.find((x) => x.id === 'A1-1')
  assert.notEqual(g.deep_verified, true, 'an unsure lens must not yield 심층검증 통과')
  // positive pair — two plain passes still earn the label
  const pass = await runWorkflow(WF, { stubAgent: deepFlagStub([{ refuted: false }, { refuted: false }]) })
  assert.equal(pass.result.findings.find((x) => x.id === 'A1-1').deep_verified, true)
})

// 확신한 반박 한 표(2표 중 1표)는 finding 을 죽이지 않지만 「심층검증 통과」 표시도 주지 않는다.
test('a confident 1-of-2 lens refute survives without the 심층검증 통과 label', async () => {
  const one = await runWorkflow(WF, { stubAgent: deepFlagStub([{ refuted: true }, { refuted: false }]) })
  const f = one.result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.status, 'reported', 'one refute out of three votes does not kill')
  assert.notEqual(f.deep_verified, true, 'a refuting lens must withhold 심층검증 통과')
  // positive pair — two plain passes still earn the label
  const pass = await runWorkflow(WF, { stubAgent: deepFlagStub([{ refuted: false }, { refuted: false }]) })
  assert.equal(pass.result.findings.find((x) => x.id === 'A1-1').deep_verified, true)
})

test('deep kill reason is plain Korean', async () => {
  const both = await runWorkflow(WF, { stubAgent: deepFlagStub([{ refuted: true }, { refuted: true }]) })
  const f = both.result.findings.find((x) => x.id === 'A1-1')
  assert.equal(f.status, 'refuted')
  assert.equal(f.refutation.reason, '심층검증 3표 중 2표가 반박')
})

test('DEEP_SCHEMA ties uncertain:true to refuted:true', async () => {
  const { captured } = await runWorkflow(WF, { stubAgent: deepFlagStub([{ refuted: false }]) })
  const s = captured['심층검증']
  assert.equal(s.properties.uncertain.type, 'boolean')
  assert.equal(s.if.properties.uncertain.const, true)
  assert.deepEqual(s.if.required, ['uncertain'])
  assert.equal(s.then.properties.refuted.const, true)
})

test('a clue id on two axes throws before any dispatch', async () => {
  const pack = {
    ...DEFAULT_PACK,
    candidate_clues: [
      { id: 'D1', axis: 2, claim: 'c', file: 'a', line: 1 },
      { id: 'D1', axis: 5, claim: 'c', file: 'a', line: 2 },
    ],
  }
  for (const args of [
    { target: 'sample', evidencePack: pack, codexFindings: [] },
    { target: 'sample', evidencePack: pack, codexFindings: [], axes: [2] },
  ]) {
    const calls = []
    await assert.rejects(
      runWorkflow(WF, { args, stubAgent: stubOneFinding(), calls }),
      (e) => e instanceof Error && e.message === '[plugin-audit] 같은 단서 id 가 두 축에 있다 — D1 (축2 · 축5)',
    )
    assert.equal(calls.length, 0)
  }
  // positive pair — the same id twice on one axis is not this error
  const same = { ...DEFAULT_PACK, candidate_clues: [
    { id: 'D1', axis: 2, claim: 'c', file: 'a', line: 1 },
    { id: 'D1', axis: 2, claim: 'c', file: 'a', line: 2 },
  ] }
  const { result } = await runWorkflow(WF, {
    args: { target: 'sample', evidencePack: same, codexFindings: [] }, stubAgent: stubOneFinding(),
  })
  assert.equal(result.assigned_axis.D1, 2)
})
