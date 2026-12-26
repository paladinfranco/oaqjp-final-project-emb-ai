"""Emotion detection using the Watson NLP Emotion Predict service."""

import requests

EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
EMOTION_HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
REQUEST_TIMEOUT_SECONDS = 10


def emotion_detector(text_to_analyze):
    """Return the raw Watson NLP emotion prediction for the given text."""
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(
        EMOTION_URL,
        json=payload,
        headers=EMOTION_HEADERS,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    return response.text
