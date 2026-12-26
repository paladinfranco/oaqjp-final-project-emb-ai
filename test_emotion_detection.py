"""Unit tests for the EmotionDetection package.

These tests call the live Watson NLP service, so they must be run from an
environment with access to it, such as the Skills Network lab.
"""

import unittest

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Check the dominant emotion detected for representative statements."""

    def assert_dominant_emotion(self, statement, expected_emotion):
        """Assert that the statement is classified with the expected emotion."""
        result = emotion_detector(statement)
        self.assertEqual(result["dominant_emotion"], expected_emotion)

    def test_joy(self):
        """A glad statement is classified as joy."""
        self.assert_dominant_emotion("I am glad this happened", "joy")

    def test_anger(self):
        """A mad statement is classified as anger."""
        self.assert_dominant_emotion("I am really mad about this", "anger")

    def test_disgust(self):
        """A disgusted statement is classified as disgust."""
        self.assert_dominant_emotion(
            "I feel disgusted just hearing about this", "disgust"
        )

    def test_sadness(self):
        """A sad statement is classified as sadness."""
        self.assert_dominant_emotion("I am so sad about this", "sadness")

    def test_fear(self):
        """A fearful statement is classified as fear."""
        self.assert_dominant_emotion(
            "I am really afraid that this will happen", "fear"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
