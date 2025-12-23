import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        client_id="45ee96b2371a4483975ca7ee01de6c5d",
        client_secret="1c7e1af280fa4e619acef98666bb1fcd",
        redirect_uri="http://127.0.0.1:8888/callback",
        scope="playlist-modify-public"
    )
)

EMOTION_MAP = {
    0: "angry",
    1: "disgusted",
    2: "fearful",
    3: "happy",
    4: "neutral",
    5: "sad",
    6: "surprised"
}

MOOD_KEYWORDS = {
    "happy": "happy upbeat pop",
    "sad": "sad acoustic chill",
    "angry": "rock metal intense",
    "neutral": "lofi chill",
    "fearful": "ambient cinematic",
    "surprised": "dance edm energetic",
    "disgusted": "alternative indie"
}

def get_tracks_for_mood(emotion_id, limit=10):
    mood = EMOTION_MAP[emotion_id]
    query = MOOD_KEYWORDS[mood]

    results = sp.search(
        q=query,
        type="track",
        limit=limit,
        market="IN"
    )

    tracks = []
    uris = []

    for item in results["tracks"]["items"]:
        tracks.append({
            "name": item["name"],
            "artist": item["artists"][0]["name"]
        })
        uris.append(item["uri"])

    return tracks, uris


def create_playlist_for_mood(emotion_id):
    mood = EMOTION_MAP[emotion_id]
    user_id = sp.current_user()["id"]

    playlist = sp.user_playlist_create(
        user=user_id,
        name=f"Moodify – {mood.capitalize()}",
        public=True,
        description=f"Auto-generated playlist based on {mood} mood"
    )

    tracks, uris = get_tracks_for_mood(emotion_id)

    if uris:
        sp.playlist_add_items(playlist["id"], uris)

    return playlist["external_urls"]["spotify"], tracks
