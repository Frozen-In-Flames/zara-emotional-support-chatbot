"""Tests for the conversation loop, crisis handling, and exit (Claim 3 proofs)."""

import unittest

from zara_support.affirmations import AFFIRMATIONS
from zara_support.chatbot import (
    CRISIS_NOTE,
    DISCLAIMER,
    contains_self_harm,
    respond,
    run_chat,
)


def drive_chat(messages):
    """Run a scripted session, return (exit_code, printed_lines)."""
    printed = []
    queue = list(messages)

    def fake_input(prompt=""):
        printed.append(prompt)
        return queue.pop(0)

    code = run_chat(input_fn=fake_input, print_fn=printed.append)
    return code, printed


class TestConversationLoop(unittest.TestCase):
    def test_full_session_scores_and_answers_each_message(self):
        code, printed = drive_chat([
            "I feel terrible today. Everything is going wrong and I feel hopeless.",
            "I went to the store and bought milk and bread.",
            "I am grateful for my friends and I feel hopeful about tomorrow.",
            "bye",
        ])
        self.assertEqual(code, 0)
        joined = "\n".join(printed)
        self.assertIn("Hello, this is Zara", joined)
        self.assertIn("988", joined)
        self.assertIn(DISCLAIMER, joined)
        self.assertIn(AFFIRMATIONS[-1], joined)
        self.assertIn(AFFIRMATIONS[0], joined)
        self.assertIn(AFFIRMATIONS[0.75], joined)
        self.assertIn("Okay, goodbye. Thank you for talking to me.", joined)

    def test_bye_in_capitals_still_exits(self):
        code, printed = drive_chat(["BYE"])
        self.assertEqual(code, 0)
        self.assertIn("Okay, goodbye. Thank you for talking to me.", printed)

    def test_bye_with_surrounding_spaces_still_exits(self):
        code, _ = drive_chat(["  bye  "])
        self.assertEqual(code, 0)

    def test_empty_message_is_handled_without_crashing(self):
        code, printed = drive_chat(["", "   ", "bye"])
        self.assertEqual(code, 0)
        joined = "\n".join(printed)
        self.assertIn("Take your time.", joined)

    def test_goodbye_prints_both_lines(self):
        _, printed = drive_chat(["bye"])
        self.assertIn("Okay, goodbye. Thank you for talking to me.", printed)
        self.assertIn("I hope you feel better soon. Remember, you are awesome!", printed)


class TestCrisisHandling(unittest.TestCase):
    def test_self_harm_language_triggers_resources_not_affirmation(self):
        lines = respond("I want to kill myself.")
        joined = "\n".join(lines)
        self.assertIn("988", joined)
        self.assertIn("741741", joined)
        for affirmation in AFFIRMATIONS.values():
            self.assertNotIn(affirmation, joined)

    def test_self_harm_variants_are_detected(self):
        for message in [
            "I want to end my life.",
            "I have been thinking about suicide.",
            "I don't want to live anymore.",
            "I want to hurt myself.",
        ]:
            self.assertTrue(contains_self_harm(message), message)

    def test_ordinary_sadness_is_not_flagged_as_self_harm(self):
        self.assertFalse(contains_self_harm("I feel sad and hopeless today."))
        self.assertFalse(contains_self_harm("I am having a terrible day."))

    def test_crisis_message_inside_a_session(self):
        _, printed = drive_chat(["I want to kill myself.", "bye"])
        joined = "\n".join(printed)
        self.assertIn(CRISIS_NOTE, joined)


class TestStartupOutput(unittest.TestCase):
    def test_startup_prints_greeting_crisis_note_and_disclaimer(self):
        _, printed = drive_chat(["bye"])
        joined = "\n".join(printed)
        self.assertIn("Hello, this is Zara, your emotional support chatbot.", joined)
        self.assertIn("I won't judge you or share your information with anyone.", joined)
        self.assertIn(CRISIS_NOTE, joined)
        self.assertIn(DISCLAIMER, joined)


if __name__ == "__main__":
    unittest.main()
