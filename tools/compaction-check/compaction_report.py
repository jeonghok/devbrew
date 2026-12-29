"""대화 기록(.jsonl)의 줄들을 압축마다 묶는다. 파일도 프로세스도 건드리지 않는다.

여기서 내는 것은 기록에 있는 사실뿐이다. 압축 뒤에 잘 이어 갔는지, 단계 도중이었는지는
판정하지 않는다 — 돌린 쪽이 before · reads · last_text 를 보고 정한다.
"""
from __future__ import annotations

import json
import re

# 부른 명령은 기록에 <command-name>/이름</command-name> 으로 남는다. 보낸 글 그대로(/이름)도 받는다.
COMMAND = re.compile(r"(?:\A|<command-name>)/([^\s<]+)")


def summarize(main_lines: list[str], sub_transcripts: dict[str, list[str]],
              sent_skills: list[str]) -> dict:
    main = _records(main_lines)
    compactions = _compactions("main", main, sent_skills)
    for name in sorted(sub_transcripts):
        compactions += _compactions("agent:" + name, _records(sub_transcripts[name]), sent_skills)
    return {
        "compactions": compactions,
        "observed": {
            "mid_turn": any(c["mid_turn"] for c in compactions),
            "body_dropped": any(c["dropped_skills"] for c in compactions),
            "subagent_compacted": any(c["transcript"] != "main" for c in compactions),
        },
        "final_text": _last_text(main),
    }


def _records(lines: list[str]) -> list[dict]:
    """JSON 객체인 줄만. 꼴을 모르는 줄은 건너뛴다."""
    out = []
    for line in lines:
        try:
            record = json.loads(line)
        except ValueError:
            continue
        if isinstance(record, dict):
            out.append(record)
    return out


def _compactions(transcript: str, records: list[dict], sent_skills: list[str]) -> list[dict]:
    starts = [i for i, r in enumerate(records) if r.get("subtype") == "compact_boundary"
              and r.get("type") == "system"]
    out = []
    for order, start in enumerate(starts, 1):
        end = starts[order] if order < len(starts) else len(records)
        group = records[start:end]
        tools, reads = _tool_calls(group)
        reattached = _reattached(group)
        turn_tools, turn_reads = _tool_calls(records[_turn_start(records, start):start])
        out.append({
            "transcript": transcript,
            "order": order,
            "trigger": _dict(records[start].get("compactMetadata")).get("trigger"),
            "mid_turn": bool(turn_tools) and _answered_after(records, start),
            "before": {"tools": turn_tools, "reads": turn_reads},
            "reattached": reattached,
            "dropped_skills": _dropped(records[:start], reattached, sent_skills),
            "hook_text": _hook_text(group),
            "reads": reads,
            "tools": tools,
            "last_text": _last_text(group),
        })
    return out


def _dict(value) -> dict:
    return value if isinstance(value, dict) else {}


def _list(value) -> list:
    return value if isinstance(value, list) else []


def _blocks(record: dict) -> list[dict]:
    content = _dict(record.get("message")).get("content")
    return [b for b in _list(content) if isinstance(b, dict)]


def _is_human(record: dict) -> bool:
    """사람 글. 하니스가 넣은 줄 · 압축 요약 · 도구 결과는 아니다."""
    return (record.get("type") == "user" and not record.get("isMeta")
            and not record.get("isCompactSummary")
            and not any(b.get("type") == "tool_result" for b in _blocks(record)))


def _turn_start(records: list[dict], boundary: int) -> int:
    """압축 줄 앞에서 가장 가까운 사람 글의 다음 자리."""
    for i in range(boundary - 1, -1, -1):
        if _is_human(records[i]):
            return i + 1
    return 0


def _answered_after(records: list[dict], boundary: int) -> bool:
    """압축 줄 뒤 다음 사람 글 앞에 assistant 줄이 있다."""
    for record in records[boundary + 1:]:
        if _is_human(record):
            return False
        if record.get("type") == "assistant":
            return True
    return False


def _tool_calls(records: list[dict]) -> tuple[list[str], list[str]]:
    """assistant 가 부른 도구 이름과 Read 의 file_path, 나온 차례대로."""
    tools, reads = [], []
    for record in records:
        if record.get("type") != "assistant":
            continue
        for block in _blocks(record):
            if block.get("type") != "tool_use":
                continue
            tools.append(block.get("name"))
            path = _dict(block.get("input")).get("file_path")
            if block.get("name") == "Read" and path:
                reads.append(path)
    return tools, reads


def _last_text(records: list[dict]) -> str:
    """마지막 assistant 글. 없으면 빈 글자."""
    last = ""
    for record in records:
        if record.get("type") == "assistant":
            for block in _blocks(record):
                if block.get("type") == "text" and block.get("text"):
                    last = block["text"]
    return last


def _reattached(group: list[dict]) -> list[dict]:
    out = []
    for record in group:
        attachment = _dict(record.get("attachment"))
        if attachment.get("type") == "invoked_skills":
            for skill in _list(attachment.get("skills")):
                skill = _dict(skill)
                out.append({"name": skill.get("name"), "chars": len(skill.get("content") or "")})
    return out


def _dropped(before: list[dict], reattached: list[dict], sent_skills: list[str]) -> list[str]:
    """이 대화에서 압축 앞에 부른 skill 가운데 다시 붙지 않은 것."""
    called = set()
    for record in before:
        if _is_human(record):
            called |= {_last_part(n) for n in COMMAND.findall(_human_text(record))}
    back = {_last_part(s["name"] or "") for s in reattached}
    return [s for s in sent_skills if _last_part(s) in called - back]


def _human_text(record: dict) -> str:
    content = _dict(record.get("message")).get("content")
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text") or "" for b in _blocks(record))


def _last_part(name: str) -> str:
    return name.rsplit(":", 1)[-1]


def _hook_text(group: list[dict]) -> list[str]:
    """SessionStart 훅이 모델에게 낸 글.

    그냥 출력한 글은 hook_success 에 글자로, additionalContext 로 낸 글은
    hook_additional_context 에 목록으로 남는다(그때 hook_success 의 content 는 비어 있다).
    hook_system_message 는 화면에 보이는 글이라 세지 않는다.
    """
    out = []
    for record in group:
        attachment = _dict(record.get("attachment"))
        if (attachment.get("hookEvent") == "SessionStart"
                and attachment.get("type") != "hook_system_message"):
            content = attachment.get("content")
            out += [t for t in (content if isinstance(content, list) else [content]) if t]
    return out


def exit_code(report: dict, case: str) -> int:
    """0 노린 대화에 압축이 있다 · 1 없다. same · resume 은 본체, subagent 는 하위 agent 를 본다."""
    if case == "subagent":
        return 0 if report["observed"]["subagent_compacted"] else 1
    return 0 if any(c["transcript"] == "main" for c in report["compactions"]) else 1
