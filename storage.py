# I acknowledge the use of Google AI Studio (Gemini, Google, https://aistudio.google.com/)
# to review drafts of my code and provide feedback on syntax, indentation, typing errors,
# and program logic. All code was written and corrected by me.import json
import json
import os

DATA_FILE = "workouts.json"


def load_data(filename=DATA_FILE):
    """Load workouts and weekly target from JSON, or return empty defaults."""
    # First time opening the app? Start fresh if the file does not exist yet
    if not os.path.exists(filename):
        return [], 0.0

    try:
        with open(filename, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, ValueError, OSError):
        # Empty or broken JSON file should not crash the program
        return [], 0.0

    if not isinstance(data, dict):
        return [], 0.0

    sessions = data.get("sessions", [])
    if not isinstance(sessions, list):
        sessions = []

    target = data.get("weekly_target", 0.0)
    if not isinstance(target, (int, float)) or target < 0:
        target = 0.0

    return sessions, float(target)


def save_data(sessions, weekly_target, filename=DATA_FILE):
    """Save workouts and weekly target into a JSON file."""
    data = {
        "weekly_target": weekly_target,
        "sessions": sessions,
    }

    try:
        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except OSError:
        return False