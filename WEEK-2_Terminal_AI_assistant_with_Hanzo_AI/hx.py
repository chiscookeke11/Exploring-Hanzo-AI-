import os
import requests
import sys
import argparse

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



    try:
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
    except requests.exceptions.Timeout:
        raise SystemExit("The request timed out. Try again.")
    except requests.exceptions.RequestException:
        raise SystemExit("Could not reach the Hanzo API. Check your internet connection.")

    if response.status_code != 200:
        raise SystemExit(F"Error {response.status_code}: {response.text[:300]}")

    message = response.json()["choices"][0]["message"]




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
    "Do not sign your reply."
)


TLDR_PROMPT = (
    "Summarize the text for a busy reader. Reply with one sentence saying what "
    "it is, then 3 to 5 short bullet points with the key points. Do not add "
    "information that is not in the text."
)

ELI5_PROMPT = (
    "Explain concepts using very simple words"
    "Use relatable, everyday examples"
    "Avoid complicated technical terms"
    "Break complicated ideas into smaller explanations"
    "Preserve the original meaning."
)



def is_file(text):
    """True if `text` is the name of a real file."""
    try:
        return Path(text).is_file()
    except OSError:
        return False



def read_input(source, allow_text=True):
    """Get the text to explain: from the command line or from a pipe"""
    if source:
        if is_file(source):
            return Path(source).read_text(encoding="utf-8", errors="replace")
        if allow_text:
            return source
        raise SystemExit(f"File not found: {source}")
    if not sys.stdin.isatty():
        return sys.stdin.read()
    raise SystemExit("No input. Give a file, some text, or pipe text in")


def run(args, system_prompt, text):
    """The steps every command shares: check, ask, print."""
    if not text.strip():
        raise SystemExit("The input is empty.")
    print(ask(system_prompt, text, model=args.model, max_tokens=args.max_tokens))


def cmd_explain(args):
    run(args, EXPLAIN_PROMPT, read_input(args.source))



def cmd_tldr(args):
    run(args, TLDR_PROMPT, read_input(args.source, allow_text=True))


def cmd_eli5(args):
    run(args, ELI5_PROMPT, read_input(args.source, allow_text=True) )



def build_parser():
    parser = argparse.ArgumentParser(
        prog="hx", description="A tiny terminal AI assistant powered by Hanzo."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)


    # options shared by every command live in one "Parent" parser.
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("-m", "--model", default=MODEL, help=f"model to use (default: {MODEL})")
    common.add_argument("--max-tokens", type=int, default=2000, help="Longest answer allowed")



    explain = subparsers.add_parser("explain", parents=[common], help="explain an error message or log")
    explain.add_argument("source", nargs="?", help="a file, or the error text (or pipe it in)")
    explain.set_defaults(func=cmd_explain)

    tldr = subparsers.add_parser("tldr", parents=[common], help="Summarize a file")
    tldr.add_argument("source", nargs="?", help="The file to summarize (or pipe text in)")
    tldr.set_defaults(func=cmd_tldr)

    eli5 = subparsers.add_parser(
        "eli5",
        parents=[common],
        help="Explain a concept like you are 5"
        )
    eli5.add_argument("source", nargs="?", help="The file to breakdown to you like you are 5")
    eli5.set_defaults(func=cmd_eli5)

    return parser


def main():
    args = build_parser().parse_args()
    args.func(args)


if __name__ == "__main__":
    main()