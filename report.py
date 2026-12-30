"""Grades the stored replies and prints a table.

    uv run report.py results/scratch.jsonl
"""
import json
import sys
from collections import defaultdict

from grading import same
from methods import outcome
from questions import QUESTIONS


def graded(path: str):
    """One row per run and method. The enforced tool and the plain one share their first reply."""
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
                         "unread": strict is None, "right_if_forgiving": same(forgiving, run["answer"]),
                         "kind": QUESTIONS[run["question"]][0]}


def main() -> None:
    cells = defaultdict(list)
    for row in graded(sys.argv[1]):
        cells[row["model"], row["method"]].append(row)
    print(f"{'model':10} {'method':9} {'runs':>5} {'right':>6} {'no answer':>10} {'right if forgiving':>19} {'tokens out':>11}")
    for (model, method), rows in sorted(cells.items()):
        share = lambda key: f"{sum(row[key] for row in rows) / len(rows):.0%}"
        tokens = sum(row["reply"]["tokens_out"] for row in rows) / len(rows)
        print(f"{model:10} {method:9} {len(rows):5} {share('right'):>6} {share('unread'):>10} "
              f"{share('right_if_forgiving'):>19} {tokens:11.0f}")


if __name__ == "__main__":
    main()
