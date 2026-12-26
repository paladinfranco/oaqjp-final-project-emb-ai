"""Offline unit tests for the error handling of the application."""

import unittest
from unittest.mock import Mock, patch

import requests

from EmotionDetection import EmotionServiceError, emotion_detector
from server import app


def fake_response(status_code, text=""):
    """Build a real response object with the given status code and body."""
    response = requests.Response()
    response.status_code = status_code
    response._content = text.encode()  # pylint: disable=protected-access
    return response


class TestEmotionDetectorErrors(unittest.TestCase):
    """Check how emotion_detector reacts to service errors."""

    def test_invalid_text_returns_none_values(self):
        """A 400 response produces a dictionary filled with None."""
        with patch("requests.post", return_value=fake_response(400)):
            result = emotion_detector("")
        self.assertEqual(
            result,
            {
                "anger": None,
                "disgust": None,
                "fear": None,
                "joy": None,
                "sadness": None,
                "dominant_emotion": None,
            },
        )

    def test_network_errors(self):
        """Connection problems are reported as service errors."""
        for error in (requests.ConnectionError(), requests.Timeout()):
            with self.subTest(error=type(error).__name__):
                with patch("requests.post", side_effect=error):
                    with self.assertRaises(EmotionServiceError):
                        emotion_detector("Hello")

    def test_http_errors(self):
        """Error statuses other than 400 are reported as service errors."""
        for status_code in (404, 429, 500, 503):
            with self.subTest(status_code=status_code):
                with patch(
                    "requests.post", return_value=fake_response(status_code)
                ):
                    with self.assertRaises(EmotionServiceError):
                        emotion_detector("Hello")

    def test_unexpected_bodies(self):
        """Malformed successful responses are reported as service errors."""
        bodies = (
            "",
            "<html></html>",
            "null",
            "{}",
            '{"emotionPredictions": []}',
            '{"emotionPredictions": [{"emotion": {"joy": 1}}]}',
        )
        for body in bodies:
            with self.subTest(body=body):
                with patch("requests.post", return_value=fake_response(200, body)):
                    with self.assertRaises(EmotionServiceError):
                        emotion_detector("Hello")


class TestServerErrors(unittest.TestCase):
    """Check the messages shown to the user when something goes wrong."""

    def setUp(self):
        """Create a test client for the Flask application."""
        self.client = app.test_client()

    def test_blank_text(self):
        """Missing, empty and whitespace-only texts are reported as invalid."""
        for query in ("", "?textToAnalyze=", "?textToAnalyze=%20%20"):
            with self.subTest(query=query):
                post = Mock(return_value=fake_response(400))
                with patch("requests.post", post):
                    response = self.client.get(f"/emotionDetector{query}")
                self.assertEqual(response.text, "Invalid text! Please try again!")
                sent_text = post.call_args.kwargs["json"]["raw_document"]["text"]
                self.assertEqual(sent_text, "")

    def test_service_unavailable(self):
        """Service failures are logged and shown as a friendly message."""
        with patch("requests.post", side_effect=requests.Timeout()):
            with self.assertLogs(app.logger, "ERROR"):
                response = self.client.get("/emotionDetector?textToAnalyze=Hello")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.text, "Service unavailable! Please try again later!"
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
