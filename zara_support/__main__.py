"""Entry point: python -m zara_support"""

from .chatbot import run_chat


def main():
    raise SystemExit(run_chat())


if __name__ == "__main__":
    main()
