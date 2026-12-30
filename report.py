"""Grades the stored replies and prints tables.

    uv run report.py results/full.jsonl            right answers per model and method
    uv run report.py results/full.jsonl kinds      the same for each kind of question
    uv run report.py results/full.jsonl mistakes   what went wrong in the wrong answers
"""
import json
import random
import sys
from collections import Counter, defaultdict

from grading import same
from methods import outcome
from questions import CANNOT, QUESTIONS

WAYS = ["value", "marker", "tool", "enforced", "working"]


def graded(path: str):
    """One row per run and way to hand in. The enforced tool and the plain one share their first reply."""
    for line in open(path):
        run = json.loads(line)
        if "error" in run:
            continue
        ways = {run["method"]: run["replies"][-1]}
        if run["method"] == "tool":
            ways = {"tool": run["replies"][0], "enforced": run["replies"][-1]}
        for way, reply in ways.items():
            strict, forgiving = outcome(run["method"], reply)
            yield run | {"method": way, "reply": reply, "value": strict, "right": same(strict, run["answer"]),
                         "right_if_forgiving": same(forgiving, run["answer"]), "kind": QUESTIONS[run["question"]][0]}


def margin(rows: list[dict], minus: list[dict] = ()) -> tuple[float, float]:
    """The middle 95% of the score, or of the difference to other rows, if other questions had been drawn.
    Questions are drawn and not runs, because three runs of one question say little more than one."""
    points = defaultdict(float)
    for sign, group in ((1, rows), (-1, minus)):
        for row in group:
            points[row["question"]] += sign * row["right"] / len(group)
    values, draw = [points[name] for name in sorted(points)], random.Random(1)
    totals = sorted(sum(draw.choices(values, k=len(values))) for _ in range(2000))
    return totals[50], totals[1949]


def mistake(row: dict) -> str:
    value, reply = row["value"], row["reply"]
    if value is None:
        return "no answer in the right form"
    if row["answer"] == CANNOT:
        return "made up what was missing"
    if value == CANNOT:
        return "said it cannot be determined"
    return "known mistake" if any(same(value, wrong) for wrong in row["mistakes"].values()) else "some other value"


def main() -> None:
    cells, view = defaultdict(list), sys.argv[2] if len(sys.argv) > 2 else "scores"
    for row in graded(sys.argv[1]):
        cells[row["model"], row["method"]].append(row)
    share = lambda rows, key="right": f"{sum(row[key] for row in rows) / len(rows):.0%}"
    if view == "scores":
        print(f"{'model':10} {'method':9} {'runs':>5} {'right':>6} {'margin':>11} {'no answer':>10} {'if forgiving':>13} {'tokens':>7}")
    for (model, way), rows in sorted(cells.items(), key=lambda cell: (cell[0][0], WAYS.index(cell[0][1]))):
        if view == "scores":
            low, high = margin(rows)
            nothing = f"{sum(row['value'] is None for row in rows) / len(rows):.0%}"
            used = sum(sum(reply["tokens_out"] for reply in (row["replies"][:1] if way == "tool" else row["replies"])) for row in rows)
            print(f"{model:10} {way:9} {len(rows):5} {share(rows):>6} {f'{low:.0%}-{high:.0%}':>11} {nothing:>10} "
                  f"{share(rows, 'right_if_forgiving'):>13} {used / len(rows):7.0f}")
        elif view == "kinds":
            kinds = dict.fromkeys(kind for kind, _ in QUESTIONS.values())
            print(f"{model:10} {way:9}", *(f"{kind} {share([row for row in rows if row['kind'] == kind]):>4}  " for kind in kinds))
        else:
            wrong = Counter(mistake(row) for row in rows if not row["right"])
            print(f"{model:10} {way:9} {wrong.total():4} wrong:", ", ".join(f"{count} {what}" for what, count in wrong.most_common()))


if __name__ == "__main__":
    main()
