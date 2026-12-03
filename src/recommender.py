import csv
from dataclasses import dataclass
from typing import Dict, List, Tuple


@dataclass
class Song:
    """Represents a song track and its audio/metadata attributes."""

    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float


@dataclass
class UserProfile:
    """Represents a user's music preferences for OOP recommendation."""

    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool


def load_songs(csv_path: str) -> List[Dict]:
    """Load songs from a CSV file and cast numeric columns to int or float."""
    songs: List[Dict] = []
    with open(csv_path, mode="r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            songs.append(
                {
                    "id": int(row["id"]),
                    "title": row["title"].strip(),
                    "artist": row["artist"].strip(),
                    "genre": row["genre"].strip().lower(),
                    "mood": row["mood"].strip().lower(),
                    "energy": float(row["energy"]),
                    "tempo_bpm": float(row["tempo_bpm"]),
                    "valence": float(row["valence"]),
                    "danceability": float(row["danceability"]),
                    "acousticness": float(row["acousticness"]),
                }
            )
    return songs


def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """Compute a weighted relevance score and explanation list for a song."""
    score = 0.0
    reasons: List[str] = []

    fav_genre = str(user_prefs.get("genre", "")).strip().lower()
    if fav_genre and song["genre"].strip().lower() == fav_genre:
        score += 2.0
        reasons.append("genre match (+2.00)")

    fav_mood = str(user_prefs.get("mood", "")).strip().lower()
    if fav_mood and song["mood"].strip().lower() == fav_mood:
        score += 1.0
        reasons.append("mood match (+1.00)")

    if "energy" in user_prefs and user_prefs["energy"] is not None:
        target_energy = float(user_prefs["energy"])
        proximity = max(0.0, 1.0 - abs(float(song["energy"]) - target_energy))
        score += proximity
        reasons.append(f"energy proximity (+{proximity:.2f})")

    return round(score, 4), reasons


def recommend_songs(
    user_prefs: Dict, songs: List[Dict], k: int = 5
) -> List[Tuple[Dict, float, str]]:
    """Score all songs, sort from highest to lowest score, and return top k items."""
    scored_songs: List[Tuple[Dict, float, str]] = []
    for song in songs:
        total_score, reasons = score_song(user_prefs, song)
        explanation = ", ".join(reasons) if reasons else "no direct feature match (+0.00)"
        scored_songs.append((song, total_score, explanation))

    scored_songs.sort(key=lambda item: item[1], reverse=True)
    return scored_songs[:k]


class Recommender:
    """Object-oriented music recommender operating on Song and UserProfile objects."""

    def __init__(self, songs: List[Song]):
        """Store the catalog of Song objects."""
        self.songs = songs

    def _score_song_obj(self, user: UserProfile, song: Song) -> Tuple[float, List[str]]:
        """Score a Song instance against a UserProfile."""
        score = 0.0
        reasons: List[str] = []

        if user.favorite_genre and song.genre.strip().lower() == user.favorite_genre.strip().lower():
            score += 2.0
            reasons.append("genre match (+2.00)")

        if user.favorite_mood and song.mood.strip().lower() == user.favorite_mood.strip().lower():
            score += 1.0
            reasons.append("mood match (+1.00)")

        proximity = max(0.0, 1.0 - abs(song.energy - user.target_energy))
        score += proximity
        reasons.append(f"energy proximity (+{proximity:.2f})")

        acoustic_match = (user.likes_acoustic and song.acousticness >= 0.5) or (
            not user.likes_acoustic and song.acousticness < 0.5
        )
        if acoustic_match:
            score += 0.5
            reasons.append("acoustic preference (+0.50)")

        return round(score, 4), reasons

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        """Return the top k Song objects sorted by descending score."""
        ranked = sorted(
            self.songs,
            key=lambda song: self._score_song_obj(user, song)[0],
            reverse=True,
        )
        return ranked[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        """Return a readable explanation string for why a song matched the user."""
        total_score, reasons = self._score_song_obj(user, song)
        reason_str = ", ".join(reasons) if reasons else "no direct feature match"
        return f"Score {total_score:.2f} — {reason_str}"