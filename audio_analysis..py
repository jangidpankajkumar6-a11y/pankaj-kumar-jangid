import librosa
import numpy as np


def analyze_audio(audio_file):
    """
    Returns:
    transcript (string)
    concept_score (0-100)
    confidence (0-100)
    fluency (0-100)
    clarity (0-100)
    summary (string)
    """

    # -----------------------------
    # Placeholder (Member 2 & 3)
    # -----------------------------
    transcript = ""
    concept_score = 0
    summary = ""

    # -----------------------------
    # Load Audio
    # -----------------------------
    y, sr = librosa.load(audio_file, sr=None)

    duration = librosa.get_duration(y=y, sr=sr)

    rms = np.mean(librosa.feature.rms(y=y))
    zcr = np.mean(librosa.feature.zero_crossing_rate(y))

    # -----------------------------
    # Confidence
    # -----------------------------
    confidence = min(100, rms * 900)
    confidence = max(0, confidence)

    # -----------------------------
    # Fluency
    # -----------------------------
    if duration >= 15:
        fluency = 95
    elif duration >= 10:
        fluency = 90
    elif duration >= 7:
        fluency = 80
    elif duration >= 5:
        fluency = 70
    else:
        fluency = 60

    # -----------------------------
    # Clarity
    # -----------------------------
    clarity = 100 - (zcr * 180)
    clarity = max(0, min(100, clarity))

    # -----------------------------
    # Return
    # -----------------------------
    return (
        transcript,
        concept_score,
        round(confidence, 2),
        round(fluency, 2),
        round(clarity, 2),
        summary
    )


# -----------------------------
# Test
# -----------------------------
if __name__ == "__main__":

    audio_file = "sample.wav"

    transcript, score, confidence, fluency, clarity, summary = analyze_audio(audio_file)

    print("Transcript :", transcript)
    print("Concept Score :", score)
    print("Confidence :", confidence)
    print("Fluency :", fluency)
    print("Clarity :", clarity)
    print("Summary :", summary)