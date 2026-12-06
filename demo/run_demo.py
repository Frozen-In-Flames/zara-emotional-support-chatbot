"""Scripted demo runner: python demo/run_demo.py

Replays the bundled demo conversation from demo/conversation.txt
through the chatbot and prints the full scored exchange. Nothing is
written to disk by this script: to record the transcript, redirect
its output, for example:
    python demo/run_demo.py > demo/transcript.md
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from zara_support.chatbot import CRISIS_NOTE, DISCLAIMER, GOODBYE_LINES, GREETING_LINES, respond  # noqa: E402


def load_conversation(path):
    """Return (before, messages, after) parsed from a demo file.

    Lines starting with '#' carry the scripted self-reported feelings.
    Other non-empty lines are the user messages, in order.
    """
    before = None
    after = None
    messages = []
    with open(path, encoding="utf-8") as handle:
        for raw in handle:
            line = raw.strip()
            if not line:
                continue
            if line.startswith("#"):
                lowered = line.lower()
                if "before:" in lowered:
                    before = line.split("before:", 1)[1].strip()
                elif "after:" in lowered:
                    after = line.split("after:", 1)[1].strip()
                continue
            messages.append(line)
    return before, messages, after


def main():
    demo_dir = os.path.dirname(os.path.abspath(__file__))
    before, messages, after = load_conversation(
        os.path.join(demo_dir, "conversation.txt"))
    print("# Zara Emotional Support Chatbot: demo transcript")
    print()
    print("Scripted demo conversation, replayed through the chatbot.")
    print(f"Self-reported feeling before: {before}")
    print()
    for line in GREETING_LINES:
        print(f"Zara: {line}")
    print()
    print(f"Zara: {CRISIS_NOTE}")
    print()
    print(f"Zara: {DISCLAIMER}")
    print()
    for message in messages:
        print(f"You: {message}")
        if message.strip().lower() == "bye":
            for line in GOODBYE_LINES:
                print(f"Zara: {line}")
            break
        for line in respond(message):
            print(f"Zara: {line}")
        print()
    print(f"Self-reported feeling after: {after}")
    print()
    print("Note: the before and after feelings are scripted lines in the")
    print("demo file, one scripted run, not a measured result.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
