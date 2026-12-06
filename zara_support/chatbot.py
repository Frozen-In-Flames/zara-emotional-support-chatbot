"""The Zara Emotional Support Chatbot conversation loop.

Listens to the user, ranks the feeling in each message on a -1 to +1
scale, and answers with the positive affirmation nearest to that
feeling. Everything runs locally: nothing is stored, nothing is sent
anywhere, and the conversation ends when the user types "bye".

The chatbot is a supportive companion prototype, not a medical device.
It does not diagnose, treat, or prevent any condition, and it is not a
substitute for professional help. Its affirmations are supportive
messages, not medical advice. If a message contains self-harm language,
the chatbot offers crisis resources and does not attempt to counsel.
"""

from __future__ import annotations

from .affirmations import nearest_affirmation
from .sentiment import score_text

__all__ = [
    "CRISIS_NOTE",
    "DISCLAIMER",
    "GREETING_LINES",
    "GOODBYE_LINES",
    "contains_self_harm",
    "respond",
    "run_chat",
]

GREETING_LINES = [
    "Hello, this is Zara, your emotional support chatbot.",
    "I'm here to listen to your problems and make you feel better.",
    "You can tell me anything you want. I won't judge you or share your information with anyone.",
    "You can end the conversation at any time by typing 'bye'.",
]

GOODBYE_LINES = [
    "Okay, goodbye. Thank you for talking to me.",
    "I hope you feel better soon. Remember, you are awesome!",
]

CRISIS_NOTE = (
    "If you are in crisis or thinking about harming yourself, "
    "please reach out right now:\n"
    "  Call or text 988 (Suicide and Crisis Lifeline, US)\n"
    "  Text HOME to 741741 (Crisis Text Line, US)"
)

DISCLAIMER = (
    "Note: Zara is a supportive companion prototype, not a medical device. "
    "It does not diagnose, treat, or prevent any condition, and it is not "
    "a substitute for professional help. Affirmations are supportive "
    "messages, not medical advice."
)

# Phrases that signal a user may be thinking about harming themselves.
# Matching is deliberately broad: a match offers resources, never a
# diagnosis and never counselling.
_SELF_HARM_PHRASES = (
    "kill myself",
    "killing myself",
    "end my life",
    "ending my life",
    "take my own life",
    "hurt myself",
    "hurting myself",
    "harm myself",
    "harming myself",
    "self harm",
    "self-harm",
    "suicide",
    "suicidal",
    "want to die",
    "wish i was dead",
    "wish i were dead",
    "don't want to live",
    "do not want to live",
    "no reason to live",
)


def contains_self_harm(text):
    """Return True when a message contains self-harm language."""
    lowered = text.lower()
    return any(phrase in lowered for phrase in _SELF_HARM_PHRASES)


def print_startup(print_fn=print):
    """Print the greeting, the crisis-resource note, and the disclaimer."""
    for line in GREETING_LINES:
        print_fn(line)
    print_fn("")
    print_fn(CRISIS_NOTE)
    print_fn("")
    print_fn(DISCLAIMER)
    print_fn("")


def respond(message):
    """Return the list of reply lines for one user message.

    A self-harm message gets the crisis-resource note instead of a
    plain affirmation. Any other message gets its sentiment score and
    the nearest affirmation. An empty message gets a gentle prompt to
    share, with no score and no crash.
    """
    if contains_self_harm(message):
        return [
            "Thank you for trusting me with that. I am not able to counsel you, "
            "but please reach out to someone who can help right now:",
            CRISIS_NOTE,
        ]
    if not message.strip():
        return ["Take your time. You can tell me anything when you are ready."]
    score = score_text(message)
    key, affirmation = nearest_affirmation(score)
    return [f"(feeling score: {score:+.2f}, nearest affirmation: {key:+.2f})",
            affirmation]


def run_chat(input_fn=input, print_fn=print):
    """Run the conversation loop. Returns 0 on a clean exit.

    The loop repeats until the user types "bye" (any case), then prints
    the goodbye lines and returns. Nothing is written to disk and no
    network call is made anywhere in this loop.
    """
    print_startup(print_fn)
    while True:
        message = input_fn("How are you feeling today? ")
        if message.strip().lower() == "bye":
            for line in GOODBYE_LINES:
                print_fn(line)
            return 0
        for line in respond(message):
            print_fn(line)
