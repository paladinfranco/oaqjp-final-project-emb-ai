"""Emotion detection package based on the Watson NLP library."""
# The package name is a project requirement.
# pylint: disable=invalid-name

from .emotion_detection import EmotionServiceError, emotion_detector

__all__ = ["EmotionServiceError", "emotion_detector"]
