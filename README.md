# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Real-world streaming apps combine collaborative filtering (patterns across millions of listeners' plays, skips, and playlists) with deep audio embeddings and session context. By contrast, this CLI-first simulation uses **content-based filtering** over explicit song attributes and user preferences.
Some prompts to answer:

- What features does each `Song` use in your system
  - For example: genre, mood, energy, tempo
- What information does your `UserProfile` store
- How does your `Recommender` compute a score for each song
- How do you choose which songs to recommend

- Song stores, id, tile, artist, genre, mood, energy, tempo_bpm, valence, dancability, and acousticness.
- UserProfile stores the target's tase values, such as genre, mood, and target energy.
- Score_Song increases points when the songs match the user's preferred genre and mood
- The recommender will score every song in the catalog from highest to lowest off of the results recommended from you.

---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Paste a sample of your recommender's output here as a text block so a reader can see what it produces:

```=== Default (Pop/Happy): {'genre': 'pop', 'mood': 'happy', 'energy': 0.8} ===
  1. Sunrise City by Neon Echo [pop | happy | energy=0.82] - Score: 3.98
     Because: genre match (+2.00), mood match (+1.00), energy proximity (+0.98)
  2. Gym Hero by Max Pulse [pop | intense | energy=0.93] - Score: 2.87
     Because: genre match (+2.00), energy proximity (+0.87)
  3. Rooftop Lights by Indigo Parade [indie pop | happy | energy=0.76] - Score: 1.96
     Because: mood match (+1.00), energy proximity (+0.96)
  4. Night Drive Loop by Neon Echo [synthwave | moody | energy=0.75] - Score: 0.95
     Because: energy proximity (+0.95)
  5. Velvet Pulse by Solstice Club [house | energetic | energy=0.88] - Score: 0.92
     Because: energy proximity (+0.92)
```

---

## Experiments You Tried

Use this section to document the experiments you ran. For example:

- What happened when you changed the weight on genre from 2.0 to 0.5
- What happened when you added tempo or valence to the score
- How did your system behave for different types of users

- Changing the weight on genre will lower the genre bonus and double the energy's weight, making the rankings more sensitive to energy and mood rather than genre alone.
- Adding valence or tempo would either boost upbeat tracks rather than moodier tracks, while tempo matches along the pace.
- Upon the use of other users it would change its resuts to their listings.

---

## Limitations and Risks

Summarize some limitations of your recommender.

Examples:

- Operates on a small static CSV catalog rather than millions of tracks or real-time listening streams.
- Does not account for collaborative listening behavior, lyrics, language, recency, or user skips.
- Exact string matching (==) on genre and mood misses near-matches and can over-favor genres with more tracks or higher point weights.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

Write 1 to 2 paragraphs here about what you learned:

Building this simulation has showed me how a reccomender turns raw attributes and user preferences into ranked predictions through explicing scoring rules and ranking. Even a simple formula combining these points for genre and mood matches with closeness in energy.
Bias and unfairness can emerge from both dataset imbalances and rigid matching rules. When certain genres or moods are overrepresented or missing in a catalog, exact string matching can miss close matches or let high-weighted attributes crowd out other good fits, reinforcing filter bubbles and overlooking less-represented tracks or artists.


