import json

import methods
from grading import dig, read, same
from questions import CANNOT, QUESTIONS

# Worked out by hand, not with the formulas in questions.py.
BY_HAND = {
    "bill": 37.50, "phone": 26, "bath": 8.5, "drive": "13:05", "paint": 8, "savings": 7020, "coat": 90, "commute": 257.40,
    "flour": 3, "fence": 120, "buses": 1240, "yoghurt": 9.60, "jacket": 59, "lawn": 42, "book": 6, "train": 144,
    "parents": 110, "parents_gap": CANNOT, "gym": 277, "gym_gap": CANNOT,
}


def test_the_formulas_agree_with_the_answers_worked_out_by_hand():
    assert BY_HAND.keys() == QUESTIONS.keys()
    for name, (_, build) in QUESTIONS.items():
        text, answer, mistakes = build()
        assert same(BY_HAND[name] if isinstance(answer, str) else float(BY_HAND[name]), answer), name
        assert not any(same(float(wrong) if not isinstance(wrong, str) else wrong, answer) for wrong in mistakes.values()), name


def test_read_takes_only_the_format_that_was_asked_for():
    assert read(" 37.50\n") == 37.5 and read("**37.5**.") == 37.5 and read("9:05") == "09:05"
    assert read("Cannot be determined.") == CANNOT
    for text in ("€37.50", "37.50 euros", "1,240", "37,50", "x = 3", ""):
        assert read(text) is None, text


def test_dig_finds_the_last_value():
    assert dig("€37.50") == 37.5 and dig("That is 1,240 euros.") == 1240 and dig("37,50 €") == 37.5
    assert dig("12 + 3 = 15") == 15 and dig("He arrives at 13:05.") == "13:05" and dig("no idea") is None
    assert dig("80 km/h, so it cannot be determined") == CANNOT


def reply(text="", answer=None, raw=None):
    calls = []
    if answer is not None or raw is not None:
        calls = [{"id": "1", "type": "function",
                  "function": {"name": "submit_answer", "arguments": raw or json.dumps({"answer": answer})}}]
    return {"choices": [{"message": {"content": text, "tool_calls": calls}, "finish_reason": "stop"}],
            "usage": {"completion_tokens": 1, "cost": 0.5}}


def play(monkeypatch, *replies):
    script, seen = list(replies), []

    def ask(model, messages, tools):
        seen.append(json.loads(json.dumps(messages)))
        return script.pop(0)
    monkeypatch.setattr(methods, "ask", ask)
    return methods.run("fake", "tool", "How many?"), seen


def test_the_tool_method_goes_on_until_the_format_is_right(monkeypatch):
    result, seen = play(monkeypatch, reply("It is 3."), reply(raw="{3"), reply(answer="3 bags"), reply(answer="4"))
    assert len(result["replies"]) == 4 and result["cost"] == 2
    assert seen[1][-1]["role"] == "user" and seen[2][-1]["role"] == seen[3][-1]["role"] == "tool"
    assert methods.outcome("tool", result["replies"][0]) == (None, 3)
    assert methods.outcome("tool", result["replies"][-1]) == (4, 4)


def test_an_accepted_wrong_answer_gets_no_second_chance(monkeypatch):
    result, _ = play(monkeypatch, reply(answer="999"))
    assert len(result["replies"]) == 1


def test_the_tool_method_gives_up(monkeypatch):
    result, _ = play(monkeypatch, *[reply("I would say 3.")] * 9)
    assert len(result["replies"]) == 1 + methods.CORRECTIONS


def test_objections_never_mention_the_value():
    complaints = {methods.objection(reply(answer=text)["choices"][0]["message"]["tool_calls"][0])
                  for text in ("3 bags", "€120", "about 99")}
    assert len(complaints) == 1


def test_marker_reads_the_last_answer_line():
    assert methods.outcome("marker", {"text": "Answer: 3?\nNo.\n**Answer: 4**"}) == (4, 4)
    assert methods.outcome("marker", {"text": "So Sam needs 4 bags."}) == (None, 4)
