import json
import os
import time

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.hanzo.ai/v1/chat/completions"
api_key = os.environ.get("HANZO_API_KEY")
headers = {
    "Authorization": f"Bearer {api_key}"
}

if not api_key:
    raise SystemExit("HANZO_API_KEY is not set. Check your .env file.")



# Models to test.
CANDIDATES = [
    "enso",
    "zen-bolt",
    "hanzo/zen",
    "zen-coder",
    "zen6-flash",
    "moonshotai/kimi-k3.1-pro",
    "mistralai/mistral-large-4-1t-a52b",
    "nvidia/nemotron-3-ultra-550b-a55b",
    "minimaxai/minimax-m3.1-flash",
    "deepseek/deepseek-v4-flash",
    "google/gemini-3.1-flash-lite",
    "anthropic/claude-haiku-5.5",
    "openai/gpt-5-nano",
    "qwen/qwen3.8-flash",
]


def probe(model):
    """Send one tiny request and report what happened."""
    started = time.time()
    try:
        response = requests.post(
            API_URL,
            headers=headers,
            json={
                "model": model,
                "max_tokens": 300,
                "messages": [{
                    "role": "user",
                    "content": "Reply with exactly: Ok"
                }],
            },
            timeout=120
        )
    except requests.exceptions.RequestException as error:
        seconds = round(time.time() - started, 2)
        return {
            "model": model,
            "ok": False,
            "status": None,
            "seconds": seconds,
            "note": type(error).__name__
                }

    seconds = round(time.time() - started, 2)
    if response.status_code != 200:
        return {
            "model": model,
            "ok": False,
            "status": response.status_code,
            "seconds": seconds,
            "note": response.text[:150]
        }


    message = response.json()["choices"][0]["message"]
    answer = (message.get("content") or "").strip()
    return {
        "model": model,
        "ok": bool(answer),
        "status": 200,
        "seconds": seconds,
        "note": answer[:60] or "empty answer"
    }


results = []
for model in CANDIDATES:
    result = probe(model)
    results.append(result)
    mark = "Ok " if result["ok"] else "FAIL"
    print(f"{mark} {model:40} {result["status"]} {result["seconds"]}s {result['note']}")

working = [r["model"] for r in results if r["ok"]]

with open("working_models.json", "w", encoding="utf-8") as f:
    json.dump(working, f, indent=2)



print(f"\n{len(working)} of {len(results)} models work right now.")
print("Saved the working ones to working_models.json")
