"""Emotion detection using the Watson NLP Emotion Predict service."""

import json

import requests

EMOTION_URL = (
    "https://sn-watson-emotion.labs.skills.network"
    "/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"
)
EMOTION_HEADERS = {
    "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
}
REQUEST_TIMEOUT_SECONDS = 10
EMOTIONS = ("anger", "disgust", "fear", "joy", "sadness")


def emotion_detector(text_to_analyze):
    """Return the emotion scores and the dominant emotion for the given text.

    Every value is None when the service rejects the text as invalid, for
    example because it is blank.
    """
    payload = {"raw_document": {"text": text_to_analyze}}
    response = requests.post(
        EMOTION_URL,
        json=payload,
        headers=EMOTION_HEADERS,
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    if response.status_code == 400:
        return dict.fromkeys((*EMOTIONS, "dominant_emotion"))

    prediction = json.loads(response.text)
    scores = prediction["emotionPredictions"][0]["emotion"]
    result = {emotion: scores[emotion] for emotion in EMOTIONS}
    result["dominant_emotion"] = max(EMOTIONS, key=scores.get)
    return result
