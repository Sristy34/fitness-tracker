# I acknowledge the use of Google AI Studio (Gemini, Google, https://aistudio.google.com/)
# to review drafts of my code and provide feedback on syntax, indentation, typing errors,
# and program logic. All code was written and corrected by me.SS
from datetime import date
import statistics

# Calories burned per minute for the listed exercises
EXERCISE_RATES = {
    "Running": 10.0,
     "Cycling": 8.0,
     "Walking": 4.5,
     "Swimming": 9.0,
}


def get_intensity(effort):
    """An effort score (1-10) into an intensity label and multiplier can be used."""
    if effort < 1 or  effort > 10:
        raise ValueError("Insert a value between 1 to 10 for your effort score")

    if effort <= 3:
        return "Easy", 0.8
    elif effort <= 7:
        return "Medium", 1.0
    else:
        return "Well Done", 1.2


def calories_calculation(exercise, minutes, effort):
    """Will work out total calories burned, rounded to 1 decimal place."""
    if exercise not in EXERCISE_RATES:
        raise ValueError("Exercise not found in list.")

    rate = EXERCISE_RATES[exercise]
    label, factor = get_intensity(effort)
    total = rate * minutes * factor

    return round(total, 1)


def session_creation(exercise, minutes, effort):
    """Building a dictionary for a single workout using today's date."""
    today = date.today().strftime("%Y-%m-%d")
    label, factor = get_intensity(effort)
    calories = calories_calculation(exercise, minutes, effort)

    return {
        "date":  today,
        "exercise": exercise,
        "minutes": minutes,
        "effort": effort,
        "intensity": label,
        "calories": calories,
    }


def delete_session(sessions, index):
    """Removing a workout at the given index. Returns True if it worked."""
    if index < 0 or index >= len(sessions):
        return False

    sessions.pop(index)
    return True


def stats_calculation(sessions):
    """Returning total minutes, total calories, mean, and median calories to keep track of."""
    # Return zeros straight away if there are no workouts yet
    if not sessions:
        return {
            "count": 0,
            "total_minutes": 0,
            "total_calories": 0.0,
            "mean_calories": 0.0,
            "median_calories": 0.0,
        }

    total_mins = 0
    cal_list = []

    for s in sessions:
        total_mins += s["minutes"]
        cal_list.append(s["calories"])

    total_cals = sum(cal_list)
    mean_cals = statistics.mean(cal_list)
    median_cals = statistics.median(cal_list)

    return {
        "count": len(sessions),
        "total_minutes": total_mins,
        "total_calories": round(total_cals, 1),
        "mean_calories": round(mean_cals, 1),
        "median_calories": round(median_cals, 1),
    }


def calculate_target_progress(total_calories, weekly_target):
    """Work out % of the weekly goal reached without dividing by zero."""
    if weekly_target <= 0:
        return 0.0

    percent = (total_calories / weekly_target) * 100
    return round(percent, 1)


def by_calories(session):
    """Pulling out calories from a session knows what to compare."""
    return session["calories"]


def sort_sessions_calories(sessions):
    """Sorting workouts from highest calories burned to lowest."""
    return sorted(sessions, key=by_calories, reverse=True)


def filter_sessions_exercise(sessions, search_text):
    """Finding workouts matching the exercise name (ignores upper/lowercase)."""
    term = search_text.strip().lower()
    if term == "":
        return []

    found = []
    for s in sessions:
        if term in s["exercise"].lower():
            found.append(s)

    return found