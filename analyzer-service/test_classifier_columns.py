"""Regression test for #10. No audio, network or model files needed."""
import unittest
from unittest.mock import patch

import numpy as np

import app


class ClassifierColumns(unittest.TestCase):
    def test_analysis_uses_each_heads_positive_class_before_genre_boosts(self):
        # The positive column is first for three classifiers and second for three.
        # Asymmetric frame scores also check the reduction across frames.
        frames = np.array([[0.90, 0.10], [0.60, 0.40]], dtype=np.float32)
        with (patch.object(app, "_load_essentia") as load,
              patch.object(app.os.path, "exists", return_value=True),
              patch.object(app.mutagen, "File", return_value=None)):
            es = load.return_value
            es.MonoLoader.return_value.return_value = np.zeros(16, dtype=np.float32)
            es.RhythmExtractor2013.return_value.return_value = (120.,)
            es.TensorflowPredict2D.return_value.return_value = frames
            result = app.analyze_file(app.AnalyzeRequest(file_path="fixture.wav"))

        for key in ("mood_happy", "mood_aggressive", "danceability"):
            with self.subTest(key=key):
                self.assertEqual(result[key], 0.75)
        for key in ("mood_sad", "mood_relaxed", "mood_party"):
            with self.subTest(key=key):
                self.assertEqual(result[key], 0.25)


if __name__ == "__main__":
    unittest.main()
