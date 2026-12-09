# Fitness Tracker (CLI & Tkinter GUI)

A Python workout and calorie tracking application with both a Command-Line Interface (`cline.py`) and a Tkinter Graphical User Interface (`gui.py`), sharing core logic (`main.py`) and JSON persistence (`storage.py`).

## Project Files
- `main.py` — Core workout calculations, intensity rules, summary stats, sorting, and filtering
- `storage.py` — Loads and saves workouts and weekly targets to `workouts.json`
- `cline.py` — Interactive terminal menu (CLI)
- `gui.py` — Desktop window interface (Tkinter GUI)
- `test_app.py` — Automated unit tests (`unittest`)

## How to Run
- **CLI version:** `python cline.py`
- **GUI version:** `python gui.py`
- **Automated tests:** `python test_app.py`
