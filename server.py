"""Flask web server for the Emotion Detection application."""

from flask import Flask, render_template, request

from EmotionDetection import EmotionServiceError, emotion_detector

app = Flask(__name__)


@app.route("/")
def render_index_page():
    """Render the application home page."""
    return render_template("index.html")


@app.route("/emotionDetector")
def detect_emotion():
    """Analyze the submitted text and return the formatted result."""
    text_to_analyze = request.args.get("textToAnalyze", "").strip()

    try:
        result = emotion_detector(text_to_analyze)
    except EmotionServiceError:
        app.logger.exception("Emotion detection failed")
        # Sent with status 200 because the provided front end ignores the rest.
        return "Service unavailable! Please try again later!"

    if result["dominant_emotion"] is None:
        return "Invalid text! Please try again!"

    return (
        "For the given statement, the system response is "
        f"'anger': {result['anger']}, "
        f"'disgust': {result['disgust']}, "
        f"'fear': {result['fear']}, "
        f"'joy': {result['joy']} and "
        f"'sadness': {result['sadness']}. "
        f"The dominant emotion is {result['dominant_emotion']}."
    )


if __name__ == "__main__":
    # Listen on all interfaces so the lab's proxy can reach the application.
    app.run(host="0.0.0.0", port=5000)
