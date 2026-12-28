"""Asks every question with every method, and adds one line per run to a results file.

    uv run --env-file .env run.py --models llama --runs 3
"""
import argparse
import itertools
import json
import random
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import methods
from model import MODELS
from questions import QUESTIONS


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--models", default="llama", help=f"comma-separated: {', '.join(MODELS)}")
    parser.add_argument("--methods", default=",".join(methods.INSTRUCTIONS))
    parser.add_argument("--questions", default=",".join(QUESTIONS))
    parser.add_argument("--runs", type=int, default=1, help="per question and method")
    parser.add_argument("--parallel", type=int, default=10)
    parser.add_argument("--budget", type=float, default=0.50, help="stop starting new runs after this many dollars")
    parser.add_argument("--out", type=Path, default=Path("results/scratch.jsonl"))
    given = parser.parse_args()

    jobs = list(itertools.product(given.models.split(","), given.methods.split(","), given.questions.split(","),
                                  range(given.runs)))
    random.shuffle(jobs)
    spent, failed = [0.0], Counter()

    def one(job: tuple) -> dict | None:
        model, method, name, _ = job
        if spent[0] >= given.budget:
            return None
        text, answer, mistakes = QUESTIONS[name][1]()
        row = {"model": model, "method": method, "question": name, "text": text, "answer": answer, "mistakes": mistakes}
        try:
            row |= methods.run(model, method, text)
        except Exception as error:
            return row | {"error": f"{type(error).__name__}: {error}"}
        spent[0] += row["cost"]
        return row

    given.out.parent.mkdir(exist_ok=True)
    with ThreadPoolExecutor(given.parallel) as pool, given.out.open("a") as out:
        for row in pool.map(one, jobs):
            if row is None:
                failed["over budget"] += 1
                continue
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            if "error" in row:
                failed[row["error"][:200]] += 1
    print(f"{len(jobs)} runs, ${spent[0]:.4f}")
    for problem, count in failed.items():
        print(f"  {count}x {problem}")


if __name__ == "__main__":
    main()
