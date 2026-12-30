"""The ways to hand in an answer: value, marker, tool, and a tool that also wants the working.

The enforced tool isn't listed on its own: it is the same run as "tool", read to the end."""
import json
import re

from grading import dig, read
from model import ask

FORMAT = ('The answer must be a plain number without a unit or currency sign, such as 12.5, or a 24-hour time, such as '
          '07:30, if the question asks for a time. If the question does not give enough information to work it out, the '
          'answer is "cannot be determined".')

INSTRUCTIONS = {
    "value": "Only answer with the final value. Do not write anything else.",
    "marker": 'Work through the problem step by step. Then end with a line that has "Answer:" followed by the final value.',
    "tool": "Work through the problem step by step. Then submit the final value with the submit_answer tool.",
    "working": "Work through the problem step by step. Then submit the final value with the submit_answer tool.",
}

ANSWER = {"answer": {"type": "string", "description": FORMAT}}
WORKING = {"working": {"type": "string", "description": "The step-by-step working that leads to the answer."}}


def submit_tool(fields: dict) -> dict:
    return {"type": "function", "function": {
        "name": "submit_answer",
        "description": "Submit the final answer to the question.",
        "parameters": {"type": "object", "properties": fields, "required": list(fields)},
    }}


# A model fills in the fields in this order, so the working has to come first.
TOOLS = {"tool": submit_tool(ANSWER), "working": submit_tool(WORKING | ANSWER)}

CORRECTIONS = 3


def submitted(call: dict):
    """The text that a tool call hands in, or None if the call itself is broken."""
    try:
        answer = json.loads(call["function"]["arguments"])["answer"]
    except (ValueError, KeyError, TypeError):
        return None
    return str(answer) if call["function"]["name"] == "submit_answer" else None


def objection(method: str, call: dict) -> str | None:
    """What is wrong with the form of a submission. It must never say anything about the value."""
    answer = submitted(call)
    if answer is None:
        return 'Not submitted. Call submit_answer with the argument "answer".'
    if method == "working" and not json.loads(call["function"]["arguments"]).get("working"):
        return 'Not submitted. Fill in the argument "working" too, before "answer".'
    if read(answer) is None:
        return f"Not submitted, because the format is wrong. {FORMAT}"
    return None


def run(model: str, method: str, question: str) -> dict:
    """Every reply of the model, in order. The methods with a tool go on until an answer is accepted, so the
    first reply is what a tool without enforcement gets."""
    messages = [{"role": "user", "content": f"{question}\n\n{INSTRUCTIONS[method]} {FORMAT}"}]
    replies, cost = [], 0.0
    while True:
        body = ask(model, messages, [TOOLS[method]] if method in TOOLS else None)
        message, usage = body["choices"][0]["message"], body.get("usage") or {}
        text, calls = message.get("content") or "", message.get("tool_calls") or []
        cost += usage.get("cost") or 0
        replies.append({
            "text": text, "calls": calls, "finish": body["choices"][0]["finish_reason"], "provider": body.get("provider"),
            "tokens_out": usage.get("completion_tokens") or 0,
            "tokens_reasoning": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens") or 0,
        })
        problems = [objection(method, call) for call in calls]
        if method not in TOOLS or None in problems or len(replies) > CORRECTIONS:
            return {"replies": replies, "cost": cost}
        if calls:
            messages.append({"role": "assistant", "content": text, "tool_calls": [repaired(call) for call in calls]})
            messages += [{"role": "tool", "tool_call_id": call["id"], "content": problem}
                         for call, problem in zip(calls, problems)]
        else:
            messages.append({"role": "assistant", "content": text or "(empty reply)"})
            messages.append({"role": "user", "content": "You have not submitted an answer yet. Submit it with the "
                                                        "submit_answer tool."})


def repaired(call: dict) -> dict:
    """A provider refuses a conversation that contains arguments that aren't JSON, even the model's own."""
    try:
        json.loads(call["function"]["arguments"])
        return call
    except ValueError:
        return call | {"function": call["function"] | {"arguments": "{}"}}


def handed_in(method: str, reply: dict) -> str | None:
    """The part of a reply that counts as the answer."""
    if method == "value":
        return reply["text"]
    if method == "marker":
        marked = re.findall(r"answer:(.*)", reply["text"], re.IGNORECASE)
        return marked[-1] if marked else None
    answers = [submitted(call) for call in reply["calls"]]
    good = [answer for answer in answers if answer is not None and read(answer) is not None]
    return (good or answers or [None])[0]


def outcome(method: str, reply: dict) -> tuple:
    """The value read by the rules, and the one that a forgiving reader would find."""
    text = handed_in(method, reply)
    strict = read(text) if text is not None else None
    return strict, strict if strict is not None else dig(text or reply["text"])
