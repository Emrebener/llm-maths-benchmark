"""One POST to OpenRouter per reply, always to the same provider."""
import os
import time

import httpx

URL = "https://openrouter.ai/api/v1/chat/completions"
client = httpx.Client(timeout=180)

# One provider per model. Left alone, OpenRouter may send requests with tools somewhere else than the
# rest, and the same model can run there at another precision.
MODELS = {
    "llama": {"model": "meta-llama/llama-3.1-8b-instruct", "provider": "coreweave/bf16"},
    "nemotron": {"model": "nvidia/nemotron-3.5-lightning", "provider": "coreweave/bf16",
                 "reasoning": {"effort": "none"}},
    "ministral": {"model": "mistralai/ministral-3b-2512", "provider": "mistral"},
}


class ModelError(Exception):
    pass


def ask(name: str, messages: list[dict], tools: list[dict] | None = None) -> dict:
    """The whole response body. A busy provider gets more tries, everything else is an error."""
    body = MODELS[name] | {"messages": messages, "temperature": 0.6, "max_tokens": 2000}
    body["provider"] = {"order": [body["provider"]], "allow_fallbacks": False, "require_parameters": True}
    if tools:
        body["tools"] = tools
    problem = ""
    for attempt in range(6):
        time.sleep(3 * attempt)
        try:
            response = client.post(URL, json=body, headers={"Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}"})
            data = response.json()
        except (httpx.HTTPError, ValueError) as error:
            problem = f"{type(error).__name__}: {error}"
            continue
        # A provider can fail after OpenRouter has already sent status 200, so the body decides.
        problem = data.get("error") or (data.get("choices") or [{"error": "no choices"}])[0].get("error")
        if not problem:
            return data
        if response.status_code not in (200, 408, 429, 500, 502, 503, 504):
            break
    raise ModelError(str(problem)[:300])
