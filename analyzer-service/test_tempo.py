"""Tempo is measured in beats per minute. Only probabilities are bounded."""
import unittest

from app import _apply_context_boosts


class Tempo(unittest.TestCase):
    def test_tempo_keeps_its_units_and_boosts_are_still_bounded(self):
        for bpm in (0.0, 75.0, 122.6, 175.0):
            with self.subTest(bpm=bpm):
                scores = {"bpm": bpm, "danceability": 0.96, "mood_relaxed": 0.04}
                result = _apply_context_boosts(scores, "house metal", "", bpm)
                self.assertEqual(result["bpm"], bpm)
                self.assertEqual(result["danceability"], 1.0)
                self.assertEqual(result["mood_relaxed"], 0.0)


if __name__ == "__main__":
    unittest.main()
