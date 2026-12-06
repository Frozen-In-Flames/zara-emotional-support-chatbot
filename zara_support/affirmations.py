"""The affirmation table and nearest-key lookup.

The nine affirmations are the article's own text, kept verbatim, keyed
at -1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, and 1, exactly as the
article specifies. The reply to a message is the affirmation whose key
is nearest to the message's sentiment score.
"""

from __future__ import annotations

__all__ = ["AFFIRMATIONS", "nearest_affirmation", "nearest_key"]

# The article's nine affirmations, verbatim in wording.
AFFIRMATIONS = {
    -1: "You are not alone. You are loved and supported.",
    -0.75: "You are strong and resilient. You can overcome any challenge.",
    -0.5: "You are worthy and valuable. You deserve happiness and success.",
    -0.25: "You are brave and courageous. You can face your fears and grow.",
    0: "You are amazing and wonderful. You have so many talents and gifts.",
    0.25: "You are kind and generous. You make a positive difference in the world.",
    0.5: "You are smart and creative. You can achieve anything you set your mind to.",
    0.75: "You are confident and optimistic. You have a bright future ahead of you.",
    1: "You are Zara! You are a star! \U0001f31f",
}


def nearest_key(score):
    """Return the affirmation key nearest to a sentiment score.

    Ties (a score exactly midway between two keys) resolve to the
    lower key, because the keys are scanned in ascending order and the
    first minimum wins.
    """
    return min(AFFIRMATIONS.keys(), key=lambda key: abs(key - score))


def nearest_affirmation(score):
    """Return (key, affirmation) for the key nearest to a score."""
    key = nearest_key(score)
    return key, AFFIRMATIONS[key]
