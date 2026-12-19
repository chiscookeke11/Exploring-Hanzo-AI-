import os
import requests
import sys

from pathlib import Path
from dotenv import load_dotenv



load_dotenv()
API_URL = "https://api.hanzo.ai/v1/chat/completions"
MODEL = "enso"



def ask(system_prompt, user_text, model=MODEL, max_tokens=2000):
    """Send one question to Hanzo and return the answer text."""
    api_key = os.environ.get("HANZO_API_KEY")
    if not api_key:
        raise SystemExit("HANZO_API_KEY is not set. Check your .env file.")



    response = requests.post(
        API_URL,
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": model,
            "max_tokens": max_tokens,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
             ]
        },
        timeout=120,
    )



    if response.status_code != 200:
        raise SystemExit(f"Error {response.status_code}: {response.text[:300]}")

    message = response.json()["choices"][0]["message"]
    answer = (message.get("content") or "").strip()
    if not answer:
        raise SystemExit("The model returned an empty answer. Try a larger max_tokens.")
    return answer



EXPLAIN_PROMPT = (
    "You are a patient teacher helping a beginner programmer. The user will give "
    "you an error message, stack trace, or log. Reply in plain language with three "
    "short parts: (1) What happened, in one or two sentences. (2) The most likely "
    "cause. (3) How to fix it, as numbered steps with exact commands where helpful. "
    "Do not invent details that are not in the text. Keep it under 250 words."
)

def is_file(text):
    """True if `text` is the name of a real file."""
    try:
        return Path(text).is_file()
    except OSError:
        return False



def read_input():
    """Get the text to explain: from the command line or from a pipe"""
    if len(sys.argv) > 1:
        source = sys.argv[1]
        if is_file(source):
            return Path(source).read_text(encoding="utf-8",  errors="replace")
        return source
    if not sys.stdin.isatty():
        return sys.stdin.read()
    raise SystemExit("No input. Give a file, some text, or pipe text in.")


text = read_input()
print(ask(EXPLAIN_PROMPT, text))


# Run with: python hx_one.py 'error message' OR
# type error.log | python hx_one.py

