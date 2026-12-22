# Number Guessing Game (Python)

A command-line number guessing game built in Python where players try to deduce a randomly generated secret number between `1` and `100` within a limited number of attempts.

## Features
* **Two Difficulty Modes:** Choose between **Easy** (`10` attempts) and **Hard** (`5` attempts).
* **Interactive Feedback:** Guides the player after each guess with `"Too high"` or `"Too low"` hints.
* **Attempt Tracking:** Dynamically counts down remaining turns and handles singular/plural attempt messaging cleanly.

## Project Structure
* `main.py` — Core guessing loop, difficulty selection, and win/loss evaluation.
* `art.py` — ASCII art banner displayed at the start of the game.

## How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com<your-repo-name>.git
   cd <your-repo-name>
   ```
2. Run the game (requires Python 3):
   ```bash
   python main.py
   ```
