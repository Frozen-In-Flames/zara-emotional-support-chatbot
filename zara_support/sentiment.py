"""Sentiment ranking for the Zara Emotional Support Chatbot.

Scores a message on a -1 (most negative) to +1 (most positive) scale.
The v1 scorer is a small built-in sentiment lexicon, standard library
only, so the chatbot runs offline with zero installs. The article this
build follows specifies NLTK with the VADER sentiment analyzer; that
algorithm is available as an optional adapter behind the same scoring
interface (see get_vader_scorer) when NLTK is present. No download is
ever attempted by this module.
"""

from __future__ import annotations

import re

__all__ = [
    "score_text",
    "get_vader_scorer",
    "LEXICON",
    "NEGATIONS",
    "INTENSIFIERS",
]

# Word weights. Positive words carry positive weights, negative words
# carry negative weights. The values are a small hand-built lexicon for
# a prototype, not a clinical instrument.
LEXICON = {
    # Strongly negative.
    "terrible": -0.9,
    "awful": -0.9,
    "horrible": -0.9,
    "hopeless": -0.9,
    "depressed": -0.9,
    "miserable": -0.9,
    "worthless": -0.9,
    "useless": -0.8,
    "hate": -0.8,
    "lonely": -0.8,
    "angry": -0.8,
    "overwhelmed": -0.8,
    "grief": -0.8,
    "grieving": -0.8,
    # Negative.
    "sad": -0.7,
    "anxious": -0.7,
    "stressed": -0.7,
    "afraid": -0.7,
    "scared": -0.7,
    "frustrated": -0.7,
    "hurt": -0.7,
    "painful": -0.7,
    "failure": -0.7,
    "broken": -0.7,
    "worried": -0.6,
    "tired": -0.4,
    "exhausted": -0.6,
    "bad": -0.6,
    "cry": -0.6,
    "crying": -0.6,
    "fail": -0.6,
    "alone": -0.6,
    "disappointed": -0.6,
    "pain": -0.6,
    "empty": -0.6,
    "numb": -0.6,
    "loss": -0.6,
    "dark": -0.5,
    "sick": -0.5,
    "ill": -0.5,
    # Mildly negative.
    "hard": -0.3,
    "difficult": -0.3,
    "down": -0.4,
    "upset": -0.6,
    "nervous": -0.5,
    "fear": -0.6,
    "stress": -0.6,
    "anxiety": -0.7,
    "depression": -0.9,
    # Strongly positive.
    "wonderful": 0.9,
    "amazing": 0.9,
    "fantastic": 0.9,
    "excellent": 0.9,
    "joyful": 0.9,
    "awesome": 0.9,
    "incredible": 0.9,
    # Positive.
    "happy": 0.8,
    "grateful": 0.8,
    "thankful": 0.8,
    "love": 0.8,
    "loved": 0.8,
    "excited": 0.8,
    "brilliant": 0.8,
    "great": 0.7,
    "peaceful": 0.7,
    "beautiful": 0.7,
    "proud": 0.7,
    "confident": 0.7,
    "hopeful": 0.7,
    "success": 0.7,
    "blessed": 0.7,
    "good": 0.6,
    "calm": 0.6,
    "relaxed": 0.6,
    "strong": 0.6,
    "brave": 0.6,
    "smile": 0.6,
    "laugh": 0.6,
    "win": 0.6,
    "achieve": 0.6,
    "kind": 0.6,
    "fun": 0.6,
    "enjoy": 0.6,
    "hope": 0.6,
    # Mildly positive.
    "nice": 0.5,
    "better": 0.5,
    "lucky": 0.5,
    "bright": 0.5,
    "fine": 0.4,
    "light": 0.4,
    "okay": 0.3,
    "ok": 0.3,
}

NEGATIONS = {"not", "never", "no", "don't", "dont", "can't", "cant",
             "won't", "wont", "isn't", "isnt", "wasn't", "wasnt",
             "couldn't", "couldnt", "shouldn't", "shouldnt"}

INTENSIFIERS = {"very": 1.3, "really": 1.3, "so": 1.3,
                "extremely": 1.5, "incredibly": 1.5, "totally": 1.3}

_WORD_RE = re.compile(r"[a-z]+(?:'[a-z]+)?")


def _tokens(text):
    return _WORD_RE.findall(text.lower())


def score_text(text):
    """Score text on a -1 to +1 scale.

    The score is the mean of the lexicon weights of the sentiment words
    found, with a negation word flipping the next sentiment word and an
    intensifier word scaling it. Text with no sentiment words scores 0.
    The result is clamped to [-1, 1].
    """
    if not text:
        return 0.0
    tokens = _tokens(text)
    if not tokens:
        return 0.0
    total = 0.0
    count = 0
    negate_next = False
    boost = 1.0
    for token in tokens:
        if token in NEGATIONS:
            negate_next = True
            continue
        if token in INTENSIFIERS:
            boost = INTENSIFIERS[token]
            continue
        weight = LEXICON.get(token)
        if weight is None:
            continue
        if negate_next:
            weight = -weight
            negate_next = False
        total += weight * boost
        boost = 1.0
        count += 1
    if count == 0:
        return 0.0
    score = total / count
    return max(-1.0, min(1.0, score))


def get_vader_scorer():
    """Return a VADER-backed scorer, or None when NLTK is absent.

    This is the optional adapter for the article's exact algorithm
    (NLTK VADER). It never downloads anything: if the VADER lexicon is
    not already installed, it returns None and the built-in lexicon
    scorer stays in use. The returned callable takes text and returns
    a compound score on the same -1 to +1 scale.
    """
    try:
        from nltk.sentiment.vader import SentimentIntensityAnalyzer
    except Exception:
        return None
    try:
        analyzer = SentimentIntensityAnalyzer()
    except Exception:
        return None

    def vader_score(text):
        return float(analyzer.polarity_scores(text)["compound"])

    return vader_score
