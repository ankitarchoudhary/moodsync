# emotion_detector.py
import ssl
import certifi
import os

os.environ['SSL_CERT_FILE'] = certifi.where()
os.environ['REQUESTS_CA_BUNDLE'] = certifi.where()
ssl._create_default_https_context = ssl.create_default_context

import numpy as np
from hsemotion_onnx.facial_emotions import HSEmotionRecognizer

recognizer = HSEmotionRecognizer(model_name='enet_b0_8_best_afew')

def detect_emotion_from_image(image):
    try:
        emotion, scores = recognizer.predict_emotions(image, logits=False)
        emotion_labels = ['anger', 'contempt', 'disgust', 'fear',
                         'happy', 'neutral', 'sad', 'surprise']
        emotion_scores = {
            label: float(score) * 100
            for label, score in zip(emotion_labels, scores)
        }
        return {
            "dominant_emotion": emotion.lower(),
            "emotion_scores": emotion_scores,
            "success": True
        }
    except Exception as e:
        print(f"Error detecting emotion: {e}")
        return {
            "dominant_emotion": "neutral",
            "emotion_scores": {},
            "success": False
        }

def detect_emotion_from_webcam():
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return None
        ret, frame = cap.read()
        cap.release()
        if not ret:
            return None
        return detect_emotion_from_image(frame)
    except Exception as e:
        print(f"Webcam error: {e}")
        return None