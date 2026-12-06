"""Tests for the built-in sentiment scorer (Claim 1 proofs)."""

import unittest

from zara_support.sentiment import score_text


class TestSentimentFixtures(unittest.TestCase):
    def test_clearly_negative_scores_negative(self):
        score = score_text(
            "I feel terrible today. Everything is going wrong and I feel hopeless.")
        self.assertLess(score, -0.5)

    def test_clearly_positive_scores_positive(self):
        score = score_text(
            "I am grateful for my friends and I feel hopeful about tomorrow.")
        self.assertGreater(score, 0.5)

    def test_neutral_scores_zero(self):
        self.assertEqual(
            score_text("I went to the store and bought milk and bread."), 0.0)

    def test_mixed_sits_between_negative_and_positive(self):
        negative = score_text("I feel terrible and hopeless today.")
        mixed = score_text("I am sad but hopeful about tomorrow.")
        positive = score_text("I feel wonderful and happy today.")
        self.assertLess(negative, mixed)
        self.assertLess(mixed, positive)

    def test_sign_and_ordering_across_fixtures(self):
        fixtures = [
            ("I feel terrible and awful and hopeless.", -1.0, -0.5),
            ("I am sad and lonely today.", -1.0, -0.3),
            ("I went to the store and bought milk.", 0.0, 0.0),
            ("I feel good and calm today.", 0.3, 1.0),
            ("I feel wonderful and amazing and happy.", 0.5, 1.0),
        ]
        scores = [score_text(text) for text, _, _ in fixtures]
        for score, (_, low, high) in zip(scores, fixtures):
            self.assertGreaterEqual(score, low)
            self.assertLessEqual(score, high)
        self.assertEqual(scores, sorted(scores))

    def test_scores_stay_inside_minus_one_to_plus_one(self):
        text = " ".join(["terrible"] * 20 + ["wonderful"] * 20)
        self.assertGreaterEqual(score_text(text), -1.0)
        self.assertLessEqual(score_text(text), 1.0)


class TestSentimentNegativeControls(unittest.TestCase):
    def test_gibberish_scores_near_zero(self):
        self.assertEqual(score_text("asdf qwerty zxbjk plmokn"), 0.0)

    def test_empty_message_scores_zero(self):
        self.assertEqual(score_text(""), 0.0)
        self.assertEqual(score_text("   "), 0.0)

    def test_negation_flips_sentiment(self):
        self.assertLess(score_text("I am not happy today."), 0)
        self.assertGreater(score_text("I am not sad today."), 0)

    def test_intensifier_strengthens_sentiment(self):
        plain = score_text("I am happy today.")
        strong = score_text("I am very happy today.")
        self.assertGreater(strong, plain)


class TestVaderAdapter(unittest.TestCase):
    def test_vader_adapter_returns_none_or_callable(self):
        # No download is attempted: without NLTK installed this is None,
        # with NLTK installed it is a callable on the same -1 to +1 scale.
        from zara_support.sentiment import get_vader_scorer

        scorer = get_vader_scorer()
        if scorer is None:
            return
        score = scorer("I feel wonderful today.")
        self.assertGreaterEqual(score, -1.0)
        self.assertLessEqual(score, 1.0)
        self.assertGreater(score, 0)


if __name__ == "__main__":
    unittest.main()
