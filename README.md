# Fitness Tracker (CLI & Tkinter GUI)

A dual-interface Python workout and calorie expenditure tracking application built for **CSC-44102 (Foundations of Programming and Software Engineering)**. Both the command-line interface (`cline.py`) and the desktop GUI (`gui.py`) share the same core calculation logic (`main.py`) and JSON persistence (`storage.py`), ensuring consistent calculations and shared workout records across both versions.

---

## Main Features
- **Log Workouts:** Choose from four fixed exercise categories (`Running`, `Cycling`, `Walking`, `Swimming`), enter duration (`1–600` minutes) and effort score (`1–10`), with automatic date recording (`YYYY-MM-DD`).
- **Intensity & Calorie Estimation:** Classifies effort into `Easy` (`0.8`), `Medium` (`1.0`), or `Well Done` (`1.2`), calculating `rate × minutes × intensity_factor` rounded to 1 decimal place.
- **View & Delete Sessions:** Displays saved workouts in aligned columns (`No.`, `Date`, `Exercise`, `Min, `Effort`, `Calories`) and allows deleting records by number (CLI) or row selection (GUI).
- **Summary Statistics & Weekly Target:** Calculates workout count, total minutes, total calories, mean calories, median calories, and `%` progress toward a weekly goal (safely returning `0.0%` when the target is `0`).
- **Sort & Filter:** Ranks workouts from highest calories burned to lowest and filters sessions by exercise name (case-insensitive).
- **Persistent JSON Storage & Validation:** Automatically loads and saves workout records and targets in `workouts.json`, while rejecting invalid inputs and recovering safely from missing, empty, or corrupted JSON files.

---

## Requirements Summary
The system is designed around **20 defined requirements**:
- **Functional Requirements (`FR1–FR15`):**
  - `FR1–FR2`: Repeating 8-option terminal menu (`cline.py`) and `750×550` Tkinter desktop window (`gui.py`) providing equivalent functionality.
  - `FR3–FR8`: Fixed `EXERCISE_RATES` selection, duration (`1–600`) and effort (`1–10`) bounds, automatic `YYYY-MM-DD` date stamping, calorie math rounded to 1 decimal place, and `Easy`/`Medium`/`Well Done` intensity multipliers.
  - `FR9–FR15`: Formatted workout display, session deletion, summary statistics (total, mean, median), zero-safe weekly target `%`, calorie sorting (high to low), case-insensitive filtering, and automatic JSON persistence.
- **Non-Functional Requirements (`NFR1–NFR5`):**
  - `NFR1` (Reliability): Rejects blanks, letters, negatives, out-of-range inputs, and missing/empty/corrupted `workouts.json` files without crashing.
  - `NFR2` (Usability): Clear CLI prompts, confirmations, and Tkinter `messagebox` alerts.
  - `NFR3` (Modularity): Separates core logic (`main.py`) and JSON I/O (`storage.py`) from the CLI (`cline.py`) and GUI (`gui.py`).
  - `NFR4` (Code Quality & Testing): PEP 8 formatting, docstrings, GenAI headers, and 6 automated `unittest` tests (`test_app.py`).
  - `NFR5` (Portability): Uses only Python standard libraries with no third-party installations required.

---

## Project Structure
- `main.py` — Core workout calculations, intensity rules, summary statistics, sorting, and filtering.
- `storage.py` — Safe JSON reading, type validation, and saving (`workouts.json`).
- `cline.py` — Interactive terminal menu (Command-Line Interface).
- `gui.py` — Desktop window interface built with `tkinter` (Graphical User Interface).
- `test_app.py` — Automated `unittest` test suite covering core calculations and JSON edge cases.
- `workouts.json` — Sample saved workout records and weekly calorie target.
- `.gitignore` — Excludes Python cache (`__pycache__/`), virtual environments, and temporary files.

---

## How to Install & Run
This project uses **only Python 3.10+ / 3.11 standard libraries** (`datetime`, `statistics`, `json`, `os`, `tkinter`, `unittest`). **No `pip install` or extra dependencies are needed.**

1. Clone the repository and open the folder:
   ```bash
   git clone https://github.com/Sristy34/fitness-tracker.git
   cd fitness-tracker
   ```
2. **Run the Command-Line (CLI) version:**
   ```bash
   python cline.py
   ```
3. **Run the Desktop GUI version:**
   ```bash
   python gui.py
   ```
4. **Run the Automated Unit Tests:**
   ```bash
   python test_app.py
   ```

---

## GenAI Acknowledgement
- ** Git, GitHub & Documentation (Assessment 2): I acknowledge the use of Google Gemini (https://gemini.google.com/) as a support tool for guidance and suggestions when creating and improving the README.md, configuring .gitignore, and understanding Git/GitHub processes, including branching, pull requests, issues, and release tagging. The final decisions and implementation were my own..
 **Application Code & Report Review (Assessment 1 — Gen-AI-Assisted Reviewer):** I acknowledge the use of Google Gemini (https://gemini.google.com/) as a learning guide, syntax/indentation reviewer, and debugging assistant during the development and testing of the Python modules.
