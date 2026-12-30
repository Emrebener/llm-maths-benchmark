import json

import methods
from grading import dig, read, same
from questions import CANNOT, QUESTIONS

# Worked out by hand, not with the formulas in questions.py.
BY_HAND = {
    "bill": 37.50, "phone": 26, "bath": 8.5, "drive": "13:05", "paint": 8, "savings": 7020, "coat": 90, "commute": 257.40,
    "flour": 3, "fence": 120, "buses": 1240, "yoghurt": 9.60, "jacket": 59, "lawn": 42, "book": 6, "train": 144,
    "parents": 110, "parents_gap": CANNOT, "gym": 277, "gym_gap": CANNOT,
    "taxi": 36.12, "overtime": 583.10, "pool": 20, "muffins": 201, "interest": 2121.80, "carpet": 560.20, "water": 73.50,
    "cinema": 18.10, "pounds": 119, "roast": "16:37", "lake": 14.4, "path": 276, "printer": 209, "candle": "20:15",
    "hens": 193.60, "tank": 61, "shares": 150, "tests": 87, "bike": 195, "battery": 4.5, "packing": "14:30", "rent": 12048,
    "tiles": 198, "shifts": 410, "streaming": 77.94, "carpool": 22.70, "juice": 2, "sofa": 94,
    "parking": 10, "plank": 18, "stairs": 144, "floor": 234, "tablets": 72, "festival": 920, "ferry": 140, "cakes": 8.40,
    "watering": 8, "shirts": 52.50, "torches": 5, "bus": "08:25", "queue": 20, "notebooks": 0.40, "rental": 90, "trees": 42,
    "bakery": 11.60, "laps": 10, "library": 6.20, "aquarium": 98, "hotel": 600, "pizza": 8, "heater": 96, "music": 12,
    "flight": 245, "orchard": 1026, "swimming": 37.5, "photos": 13000, "concert": 27200, "jam": 1.25, "van": 202, "charity": 360,
    "museum": 136, "museum_gap": CANNOT, "wage": 7.5, "wage_gap": CANNOT, "oil": 48, "oil_gap": CANNOT, "boots": 75,
    "boots_gap": CANNOT, "novel": 8, "novel_gap": CANNOT, "express": 80, "express_gap": CANNOT, "plot": 126, "plot_gap": CANNOT,
    "ages": 17, "ages_gap": CANNOT, "coffee": 350, "coffee_gap": CANNOT, "pens": 0.15, "pens_gap": CANNOT,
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


def play(monkeypatch, *replies, method="tool"):
    script, seen = list(replies), []

    def ask(model, messages, tools):
        seen.append(json.loads(json.dumps(messages)))
        return script.pop(0)
    monkeypatch.setattr(methods, "ask", ask)
    return methods.run("fake", method, "How many?"), seen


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
    complaints = {methods.objection("tool", reply(answer=text)["choices"][0]["message"]["tool_calls"][0])
                  for text in ("3 bags", "€120", "about 99")}
    assert len(complaints) == 1


def test_marker_reads_the_last_answer_line():
    assert methods.outcome("marker", {"text": "Answer: 3?\nNo.\n**Answer: 4**"}) == (4, 4)
    assert methods.outcome("marker", {"text": "So Sam needs 4 bags."}) == (None, 4)


def test_the_working_is_required_and_comes_first(monkeypatch):
    assert list(methods.TOOLS["working"]["function"]["parameters"]["properties"]) == ["working", "answer"]
    full = reply(raw=json.dumps({"working": "1 + 3", "answer": "4"}))
    result, _ = play(monkeypatch, reply(answer="4"), full, method="working")
    assert len(result["replies"]) == 2 and methods.outcome("working", result["replies"][-1]) == (4, 4)
