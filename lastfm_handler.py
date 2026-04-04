# lastfm_handler.py
# Returns curated songs based on mood

MOOD_SONGS = {
    "happy": [
        {"name": "Happy", "artist": "Pharrell Williams", "youtube_search": "https://www.youtube.com/results?search_query=Pharrell+Williams+Happy"},
        {"name": "Levitating", "artist": "Dua Lipa", "youtube_search": "https://www.youtube.com/results?search_query=Dua+Lipa+Levitating"},
        {"name": "Badtameez Dil", "artist": "Pritam", "youtube_search": "https://www.youtube.com/results?search_query=Badtameez+Dil"},
        {"name": "Senorita", "artist": "Shawn Mendes", "youtube_search": "https://www.youtube.com/results?search_query=Senorita+Shawn+Mendes"},
        {"name": "Dynamite", "artist": "BTS", "youtube_search": "https://www.youtube.com/results?search_query=BTS+Dynamite"},
    ],
    "happiness": [
        {"name": "Happy", "artist": "Pharrell Williams", "youtube_search": "https://www.youtube.com/results?search_query=Pharrell+Williams+Happy"},
        {"name": "Levitating", "artist": "Dua Lipa", "youtube_search": "https://www.youtube.com/results?search_query=Dua+Lipa+Levitating"},
        {"name": "Badtameez Dil", "artist": "Pritam", "youtube_search": "https://www.youtube.com/results?search_query=Badtameez+Dil"},
        {"name": "Senorita", "artist": "Shawn Mendes", "youtube_search": "https://www.youtube.com/results?search_query=Senorita+Shawn+Mendes"},
        {"name": "Dynamite", "artist": "BTS", "youtube_search": "https://www.youtube.com/results?search_query=BTS+Dynamite"},
    ],
    "sad": [
        {"name": "Someone Like You", "artist": "Adele", "youtube_search": "https://www.youtube.com/results?search_query=Adele+Someone+Like+You"},
        {"name": "Tujhe Bhula Diya", "artist": "Mohit Chauhan", "youtube_search": "https://www.youtube.com/results?search_query=Tujhe+Bhula+Diya"},
        {"name": "Fix You", "artist": "Coldplay", "youtube_search": "https://www.youtube.com/results?search_query=Coldplay+Fix+You"},
        {"name": "Channa Mereya", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Channa+Mereya+Arijit+Singh"},
        {"name": "Let Her Go", "artist": "Passenger", "youtube_search": "https://www.youtube.com/results?search_query=Passenger+Let+Her+Go"},
    ],
    "angry": [
        {"name": "Believer", "artist": "Imagine Dragons", "youtube_search": "https://www.youtube.com/results?search_query=Imagine+Dragons+Believer"},
        {"name": "Thunderstruck", "artist": "AC/DC", "youtube_search": "https://www.youtube.com/results?search_query=ACDC+Thunderstruck"},
        {"name": "Lose Yourself", "artist": "Eminem", "youtube_search": "https://www.youtube.com/results?search_query=Eminem+Lose+Yourself"},
        {"name": "Deva Deva", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Deva+Deva+Arijit+Singh"},
        {"name": "Roar", "artist": "Katy Perry", "youtube_search": "https://www.youtube.com/results?search_query=Katy+Perry+Roar"},
    ],
    "anger": [
        {"name": "Believer", "artist": "Imagine Dragons", "youtube_search": "https://www.youtube.com/results?search_query=Imagine+Dragons+Believer"},
        {"name": "Thunderstruck", "artist": "AC/DC", "youtube_search": "https://www.youtube.com/results?search_query=ACDC+Thunderstruck"},
        {"name": "Lose Yourself", "artist": "Eminem", "youtube_search": "https://www.youtube.com/results?search_query=Eminem+Lose+Yourself"},
        {"name": "Deva Deva", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Deva+Deva+Arijit+Singh"},
        {"name": "Roar", "artist": "Katy Perry", "youtube_search": "https://www.youtube.com/results?search_query=Katy+Perry+Roar"},
    ],
    "fear": [
        {"name": "Weightless", "artist": "Marconi Union", "youtube_search": "https://www.youtube.com/results?search_query=Marconi+Union+Weightless"},
        {"name": "Breathe", "artist": "Pink Floyd", "youtube_search": "https://www.youtube.com/results?search_query=Pink+Floyd+Breathe"},
        {"name": "Kun Faya Kun", "artist": "AR Rahman", "youtube_search": "https://www.youtube.com/results?search_query=Kun+Faya+Kun+AR+Rahman"},
        {"name": "Claire de Lune", "artist": "Debussy", "youtube_search": "https://www.youtube.com/results?search_query=Debussy+Claire+de+Lune"},
        {"name": "Ik Vaari Aa", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Ik+Vaari+Aa+Arijit+Singh"},
    ],
    "surprise": [
        {"name": "Can't Stop the Feeling", "artist": "Justin Timberlake", "youtube_search": "https://www.youtube.com/results?search_query=Justin+Timberlake+Cant+Stop+The+Feeling"},
        {"name": "Uptown Funk", "artist": "Bruno Mars", "youtube_search": "https://www.youtube.com/results?search_query=Bruno+Mars+Uptown+Funk"},
        {"name": "Gallan Goodiyaan", "artist": "Yashita Sharma", "youtube_search": "https://www.youtube.com/results?search_query=Gallan+Goodiyaan"},
        {"name": "Shake It Off", "artist": "Taylor Swift", "youtube_search": "https://www.youtube.com/results?search_query=Taylor+Swift+Shake+It+Off"},
        {"name": "Wavin Flag", "artist": "K'naan", "youtube_search": "https://www.youtube.com/results?search_query=Knaan+Wavin+Flag"},
    ],
    "disgust": [
        {"name": "Stressed Out", "artist": "Twenty One Pilots", "youtube_search": "https://www.youtube.com/results?search_query=Twenty+One+Pilots+Stressed+Out"},
        {"name": "Numb", "artist": "Linkin Park", "youtube_search": "https://www.youtube.com/results?search_query=Linkin+Park+Numb"},
        {"name": "Kabira", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Kabira+Arijit+Singh"},
        {"name": "In the End", "artist": "Linkin Park", "youtube_search": "https://www.youtube.com/results?search_query=Linkin+Park+In+The+End"},
        {"name": "Phir Le Aaya Dil", "artist": "Rekha Bhardwaj", "youtube_search": "https://www.youtube.com/results?search_query=Phir+Le+Aaya+Dil"},
    ],
    "contempt": [
        {"name": "Stressed Out", "artist": "Twenty One Pilots", "youtube_search": "https://www.youtube.com/results?search_query=Twenty+One+Pilots+Stressed+Out"},
        {"name": "Numb", "artist": "Linkin Park", "youtube_search": "https://www.youtube.com/results?search_query=Linkin+Park+Numb"},
        {"name": "Kabira", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Kabira+Arijit+Singh"},
        {"name": "In the End", "artist": "Linkin Park", "youtube_search": "https://www.youtube.com/results?search_query=Linkin+Park+In+The+End"},
        {"name": "Phir Le Aaya Dil", "artist": "Rekha Bhardwaj", "youtube_search": "https://www.youtube.com/results?search_query=Phir+Le+Aaya+Dil"},
    ],
    "neutral": [
        {"name": "Tum Hi Ho", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Tum+Hi+Ho+Arijit+Singh"},
        {"name": "Shape of You", "artist": "Ed Sheeran", "youtube_search": "https://www.youtube.com/results?search_query=Ed+Sheeran+Shape+of+You"},
        {"name": "Tera Ban Jaunga", "artist": "Akhil Sachdeva", "youtube_search": "https://www.youtube.com/results?search_query=Tera+Ban+Jaunga"},
        {"name": "Blinding Lights", "artist": "The Weeknd", "youtube_search": "https://www.youtube.com/results?search_query=The+Weeknd+Blinding+Lights"},
        {"name": "Kesariya", "artist": "Arijit Singh", "youtube_search": "https://www.youtube.com/results?search_query=Kesariya+Arijit+Singh"},
    ],
}

def get_songs_by_mood(tags, limit=5):
    """
    Returns curated songs based on mood tags
    """
    for tag in tags:
        tag = tag.lower()
        if tag in MOOD_SONGS:
            return MOOD_SONGS[tag][:limit]
    return MOOD_SONGS["neutral"][:limit]