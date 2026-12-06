"""Zara Emotional Support Chatbot.

A local Python chatbot that listens, ranks how you feel, and answers
with a matched positive affirmation. No account, no cloud, no data
leaves your machine.
"""

from .affirmations import AFFIRMATIONS, nearest_affirmation, nearest_key
from .chatbot import (
    CRISIS_NOTE,
    DISCLAIMER,
    GOODBYE_LINES,
    GREETING_LINES,
    contains_self_harm,
    respond,
    run_chat,
)
from .sentiment import get_vader_scorer, score_text

__version__ = "1.0.0"

__all__ = [
    "AFFIRMATIONS",
    "CRISIS_NOTE",
    "DISCLAIMER",
    "GOODBYE_LINES",
    "GREETING_LINES",
    "contains_self_harm",
    "get_vader_scorer",
    "nearest_affirmation",
    "nearest_key",
    "respond",
    "run_chat",
    "score_text",
]
