# llm-maths-benchmark

Asks a small LLM the same new maths questions, changes only how it has to hand in its answer, and
measures how much the score moves.

**Work in progress:** so far there are 20 pilot questions and the results of a pilot run.

## The four ways to hand in an answer

| Name | What the model has to do |
|---|---|
| `value` | Answer with the final value and nothing else |
| `marker` | Work step by step, then end with a line that starts with `Answer:` |
| `tool` | Work step by step, then call a `submit_answer` tool |
| `enforced` | The same tool, but a wrong format or a missing submission is sent back, at most three times |

Every way gets the same sentence about the format. What is sent back only ever describes the format
and never says whether the value is right. `tool` and `enforced` share their first reply, so any
difference between them comes from the enforcement.

## The questions

They are everyday word problems, written for this benchmark. Each one is a function in
`questions.py` that builds the text and works out the answer from the same numbers, so other numbers
give a new question with the right answer. Some questions leave out something that is needed, and
the right answer to those is "cannot be determined".

## Running it

You need [uv](https://docs.astral.sh/uv/) and an [OpenRouter](https://openrouter.ai) API key.

```bash
cp .env.example .env    # then paste your key into it
uv run --env-file .env run.py --models llama --runs 3
uv run report.py results/scratch.jsonl
```

`run.py` stops starting new runs once it has spent $0.50, unless you set another `--budget`. The
models and their providers are listed in `model.py`.

The report on the pilot and the tests need no key:

```bash
uv run report.py results/pilot.jsonl
uv run pytest
```

## License

[MIT](LICENSE)
