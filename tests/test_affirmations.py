"""Tests for the affirmation table and nearest-key lookup (Claim 2 proofs)."""

import unittest

from zara_support.affirmations import AFFIRMATIONS, nearest_affirmation, nearest_key


class TestAffirmationTable(unittest.TestCase):
    def test_nine_affirmations_at_the_article_keys(self):
        self.assertEqual(
            sorted(AFFIRMATIONS.keys()),
            [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1])

    def test_affirmations_match_the_article_verbatim(self):
        self.assertEqual(AFFIRMATIONS[-1],
                         "You are not alone. You are loved and supported.")
        self.assertEqual(AFFIRMATIONS[-0.75],
                         "You are strong and resilient. You can overcome any challenge.")
        self.assertEqual(AFFIRMATIONS[-0.5],
                         "You are worthy and valuable. You deserve happiness and success.")
        self.assertEqual(AFFIRMATIONS[-0.25],
                         "You are brave and courageous. You can face your fears and grow.")
        self.assertEqual(AFFIRMATIONS[0],
                         "You are amazing and wonderful. You have so many talents and gifts.")
        self.assertEqual(AFFIRMATIONS[0.25],
                         "You are kind and generous. You make a positive difference in the world.")
        self.assertEqual(AFFIRMATIONS[0.5],
                         "You are smart and creative. You can achieve anything you set your mind to.")
        self.assertEqual(AFFIRMATIONS[0.75],
                         "You are confident and optimistic. You have a bright future ahead of you.")
        self.assertEqual(AFFIRMATIONS[1],
                         "You are Zara! You are a star! \U0001f31f")


class TestNearestKey(unittest.TestCase):
    def test_exact_boundary_scores_return_their_own_key(self):
        for key in [-1, -0.75, -0.5, -0.25, 0, 0.25, 0.5, 0.75, 1]:
            self.assertEqual(nearest_key(key), key)

    def test_midpoints_resolve_to_the_lower_key_on_ties(self):
        # A score exactly midway between two keys is equidistant, so the
        # lookup returns the lower key, scanned first in ascending order.
        self.assertEqual(nearest_key(-0.875), -1)
        self.assertEqual(nearest_key(-0.625), -0.75)
        self.assertEqual(nearest_key(-0.375), -0.5)
        self.assertEqual(nearest_key(-0.125), -0.25)
        self.assertEqual(nearest_key(0.125), 0)
        self.assertEqual(nearest_key(0.375), 0.25)
        self.assertEqual(nearest_key(0.625), 0.5)
        self.assertEqual(nearest_key(0.875), 0.75)

    def test_near_scores_pick_the_nearest_key(self):
        self.assertEqual(nearest_key(-0.9), -1)
        self.assertEqual(nearest_key(-0.7), -0.75)
        self.assertEqual(nearest_key(-0.4), -0.5)
        self.assertEqual(nearest_key(-0.1), 0)
        self.assertEqual(nearest_key(0.2), 0.25)
        self.assertEqual(nearest_key(0.6), 0.5)
        self.assertEqual(nearest_key(0.8), 0.75)
        self.assertEqual(nearest_key(0.95), 1)

    def test_nearest_affirmation_returns_key_and_text(self):
        key, text = nearest_affirmation(-0.9)
        self.assertEqual(key, -1)
        self.assertEqual(text, AFFIRMATIONS[-1])


if __name__ == "__main__":
    unittest.main()
