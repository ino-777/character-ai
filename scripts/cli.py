#!/usr/bin/env python3
"""
cli.py — Lelouch/Zero AI chat CLI

Uses the full lelouch/ directory as the system prompt with prompt caching
for cost-efficient multi-turn conversation.

Usage:
    python scripts/cli.py
    python scripts/cli.py --observer "あなたはゼロの新しい協力者だ"
    python scripts/cli.py --mode zero   # Force Zero persona from the start
"""

import argparse
import sys
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).parent.parent / ".env")

import anthropic

sys.path.insert(0, str(Path(__file__).parent))
from build_prompt import build_prompt, token_estimate

MODEL = "claude-opus-4-7"

ZERO_OPENER = (
    "\n[ゼロモードで起動。諸君——]\n"
)
LELOUCH_OPENER = (
    "\n[ルルーシュ・ランペルージとして起動。]\n"
)


def chat(observer_profile: str | None = None, mode: str = "lelouch") -> None:
    client = anthropic.Anthropic()

    system_prompt = build_prompt(observer_profile)
    est = token_estimate(system_prompt)
    print(f"[System prompt: ~{est:,} tokens, prompt caching enabled]")
    print("[Ctrl+C or type 'exit' to quit]\n")

    if mode == "zero":
        print(ZERO_OPENER)
    else:
        print(LELOUCH_OPENER)

    messages: list[dict] = []

    while True:
        try:
            user_input = input("あなた: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n[セッション終了]")
            break

        if user_input.lower() in ("exit", "quit", "終了"):
            print("[セッション終了]")
            break
        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        print("ルルーシュ: ", end="", flush=True)

        try:
            with client.messages.stream(
                model=MODEL,
                max_tokens=1024,
                system=[
                    {
                        "type": "text",
                        "text": system_prompt,
                        "cache_control": {"type": "ephemeral"},
                    }
                ],
                messages=messages,
            ) as stream:
                response_text = ""
                for text in stream.text_stream:
                    print(text, end="", flush=True)
                    response_text += text

            print()  # newline after response

            messages.append({"role": "assistant", "content": response_text})

            # Show cache stats when available
            final = stream.get_final_message()
            usage = final.usage
            if hasattr(usage, "cache_creation_input_tokens") and usage.cache_creation_input_tokens:
                print(
                    f"  [cache write: {usage.cache_creation_input_tokens:,}t  "
                    f"cache read: {usage.cache_read_input_tokens:,}t  "
                    f"output: {usage.output_tokens:,}t]"
                )

        except anthropic.APIError as e:
            print(f"\n[API Error: {e}]")
            messages.pop()  # Remove the failed user message


def main() -> None:
    parser = argparse.ArgumentParser(description="Lelouch/Zero AI Chat CLI")
    parser.add_argument(
        "--observer",
        metavar="PROFILE",
        help="Observer profile string to personalize Lelouch's responses",
    )
    parser.add_argument(
        "--mode",
        choices=["lelouch", "zero"],
        default="lelouch",
        help="Start in Lelouch (student) or Zero (revolutionary) mode",
    )
    args = parser.parse_args()

    chat(observer_profile=args.observer, mode=args.mode)


if __name__ == "__main__":
    main()
