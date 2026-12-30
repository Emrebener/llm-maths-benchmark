# llm-maths-benchmark

100 new everyday maths questions, three small models, and five ways to hand in an answer, to see how much of a
benchmark score comes from the harness and not from the model.

## What came out

Right answers, 300 runs per cell (100 questions, three times each):

| Method | Llama 3.1 8B | Nemotron 3.5 Lightning, reasoning off | Ministral 3B |
| --- | --- | --- | --- |
| "Only answer with the final value" | 5% | 16% | 9% |
| Work step by step, then a line with `Answer:` | 78% | 96% | 86% |
| Work step by step, then a submission tool | 4% | 31% | 80% |
| The same tool, with format checks and reminders | 4% | 46% | 88% |
| The same, with a required field for the working | 53% | 98% | 94% |

Two of the three models call a tool at once and skip the working. The checks can't repair that, a field for the working
mostly can.

These are school-level questions by one author. They compare ways to collect an answer and don't measure how good a model
is at maths in general.

## Run it

You need [uv](https://docs.astral.sh/uv/) and an [OpenRouter key](https://openrouter.ai/keys).

```bash
git clone https://github.com/Emrebener/llm-maths-benchmark && cd llm-maths-benchmark
cp .env.example .env    # and paste your key into it

uv run --env-file .env run.py --models llama
uv run report.py results/scratch.jsonl
```

That is 400 runs for about 4 cents. `run.py` stops starting new runs once it has spent $0.50, unless you set another
`--budget`. `uv run pytest` checks the benchmark itself, without a key.

To print the tables for the stored results:

```bash
uv run report.py results/full.jsonl             # scores with 95% margins
uv run report.py results/full.jsonl kinds       # per kind of question
uv run report.py results/full.jsonl mistakes    # what went wrong
```

| File | What's in it |
| --- | --- |
| `questions.py` | the questions, each a function that also works out the answer |
| `methods.py` | the ways to hand in an answer, and what the tool accepts |
| `grading.py` | reads an answer out of text and compares it |
| `model.py` | the models, each pinned to one provider |
| `run.py`, `report.py` | ask, and print tables |
| `results/full.jsonl` | every reply behind the numbers |
| `results/pilot.jsonl` | the first try, with 20 questions |
| `results/question-check.jsonl` | two stronger models on all 100 questions, to find unclear ones |

## License

[MIT](LICENSE)
