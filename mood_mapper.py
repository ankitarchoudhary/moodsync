# mood_mapper.py
# Maps detected emotions to music moods and genres

EMOTION_MUSIC_MAP = {
    "happy": {
        "tags": ["happy", "upbeat", "feel good", "pop"],
        "message": "You seem happy! 😊 Listen to these:",
        "color": "#FFD700"
    },
    "happiness": {
        "tags": ["happy", "upbeat", "feel good", "pop"],
        "message": "You seem happy! 😊 Listen to these:",
        "color": "#FFD700"
    },
    "sad": {
        "tags": ["sad", "melancholic", "emotional", "soft"],
        "message": "Feeling a little low? 😢 These songs are for you:",
        "color": "#6495ED"
    },
    "angry": {
        "tags": ["angry", "intense", "rock", "powerful"],
        "message": "Feeling angry? 😠 Let it out with these:",
        "color": "#FF4500"
    },
    "anger": {
        "tags": ["angry", "intense", "rock", "powerful"],
        "message": "Feeling angry? 😠 Let it out with these:",
        "color": "#FF4500"
    },
    "surprise": {
        "tags": ["energetic", "exciting", "dance", "electronic"],
        "message": "Feeling surprised? 😲 Try these:",
        "color": "#FF69B4"
    },
    "fear": {
        "tags": ["calm", "peaceful", "relaxing", "ambient"],
        "message": "Feeling scared? 😨 Calm down with these:",
        "color": "#9370DB"
    },
    "disgust": {
        "tags": ["chill", "indie", "alternative", "mellow"],
        "message": "Feeling off? 😒 These might help:",
        "color": "#20B2AA"
    },
    "contempt": {
        "tags": ["chill", "indie", "alternative", "mellow"],
        "message": "Feeling off? 😒 These might help:",
        "color": "#20B2AA"
    },
    "neutral": {
        "tags": ["popular", "trending", "bollywood", "hindi"],
        "message": "Feeling neutral? 😐 Here are some popular picks:",
        "color": "#808080"
    }
}

def get_music_mood(emotion):
    """
    Returns music mood based on detected emotion
    """
    emotion = emotion.lower()
    if emotion in EMOTION_MUSIC_MAP:
        return EMOTION_MUSIC_MAP[emotion]
    else:
        return EMOTION_MUSIC_MAP["neutral"]