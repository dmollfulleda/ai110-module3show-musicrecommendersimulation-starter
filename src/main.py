"""
Command line runner for the Music Recommender Simulation.

Run with:
    python -m src.main
"""

from src.recommender import load_songs, recommend_songs


def print_recommendations(label: str, user_prefs: dict, songs: list, k: int = 5) -> None:
    """Format and print top k recommendations for a user profile."""
    print(f"=== {label}: {user_prefs} ===")
    recommendations = recommend_songs(user_prefs, songs, k=k)
    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        print(
            f"  {rank}. {song['title']} by {song['artist']} "
            f"[{song['genre']} | {song['mood']} | energy={song['energy']:.2f}] "
            f"- Score: {score:.2f}"
        )
        print(f"     Because: {explanation}")
    print()


def main() -> None:
    songs = load_songs("data/songs.csv")
    print(f"Loaded songs: {len(songs)}\n")

    profiles = {
        "Default (Pop/Happy)": {"genre": "pop", "mood": "happy", "energy": 0.8},
        "Chill Lofi": {"genre": "lofi", "mood": "chill", "energy": 0.35},
        "Deep Intense Rock": {"genre": "rock", "mood": "intense", "energy": 0.9},
        "Adversarial (Pop + Sad + High Energy)": {"genre": "pop", "mood": "sad", "energy": 0.9},
    }

    for label, prefs in profiles.items():
        print_recommendations(label, prefs, songs, k=5)


if __name__ == "__main__":
    main()