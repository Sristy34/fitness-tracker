# I acknowledge the use of Google AI Studio (Gemini, Google, https://aistudio.google.com/)
# to review my initial draft of gui.py and point out indentation issues, widget casing and
# placement mistakes, missing input/button widgets, dictionary key typos, and validation
# gaps (tracked in GitHub Issue #3). I applied the fixes and retyped the corrections myself.import tkinter as tk
import tkinter as tk
from tkinter import messagebox


import main as tracker
import storage


def run_gui():
#Build and open the Fitness Tracker desktop window.
    sessions, weekly_target = storage.load_data()

# Keep app data in one dictionary so every button function can update it
    state = {
        "sessions": sessions,
        "weekly_target": weekly_target,
        "shown": list(sessions),
    }

    window = tk.Tk()
    window.title("Fitness Tracker")
    window.geometry("750x550")
    window.resizable(False, False)

    def update_summary():
#Update the sumarry stats and goal progress text at the bottom.
        stats = tracker.stats_calculation(state["sessions"])
        progress = tracker.calculate_target_progress(
            stats["total_calories"], state["weekly_target"]
        )
        text = (
            f"Workouts:{stats['count']}  | "
            f"Total Minutes:{stats['total_minutes']} | "
            f"Total Calories: {stats['total_calories']} kcal\n"
            f"Mean:{stats['mean_calories']} kcal | "
            f"Median: {stats['median_calories']} kcal | "
            f"Weekly Target:{state['weekly_target']} kcal ({progress}%)"
        )

        summary_label.config(text=text)

    def refresh_list(items):
#Show the given list of workouts in the listbox.
        state["shown"] = items
        workout_box.delete(0, tk.END)

        for i, s in enumerate(items, start=1):
            effort_text = f"{s['effort']} ({s['intensity']})"
            row = (
                f"{i:<4} {s['date']:<12} {s['exercise']:<10} "
                f"{s['minutes']:<5} {effort_text:<16} {s['calories']:<8}"
            )
            workout_box.insert(tk.END, row)

        update_summary()

    def add_clicked():
#Validate inputs, log a new workout, and save to JSON.
        exercise = exercise_var.get()
        mins_raw = mins_entry.get().strip()
        effort_raw = effort_entry.get().strip()

        if mins_raw == "" or effort_raw == "":
            messagebox.showerror("Missing Input", "Please enter minutes and effort.")
            return
        try: 
            mins = int(mins_raw)
            effort = int(effort_raw)
        except ValueError:
            messagebox.showerror("Invalid Input", "Use whole numbers only.")
            return

        if mins < 1 or mins > 600:
            messagebox.showerror(" Invalid Duration", "Minutes must be 1 to 600.")
            return
        if effort < 1 or effort > 10:
            messagebox.showerror("Invalid Effort", "Effort must be 1 to 10.")
            return

        new_item = tracker.session_creation(exercise, mins, effort)
        state["sessions"].append(new_item)
        storage.save_data(state["sessions"], state["weekly_target"])

        mins_entry.delete(0, tk.END)
        effort_entry.delete(0, tk.END)
        refresh_list(state["sessions"])
        messagebox.showinfo(
            "Saved",
            f"Logged {new_item['exercise']} ({new_item['calories']}kcal).",
        )

    def delete_clicked():
    #Delete whichever workout row the user clicked.
        selected = workout_box.curselection()
        if not selected:
            messagebox.showwarning("No Selection", "Click a workout first.")
            return

        chosen = state["shown"][selected[0]]
        real_index = state["sessions"].index(chosen)

        tracker.delete_session(state["sessions"], real_index)
        storage.save_data(state["sessions"], state["weekly_target"])
        refresh_list(state["sessions"])
        messagebox.showinfo("Deleted", " Workout deleted.")

    def sort_clicked():
        """Show workouts ranked from highest calories burned to lowest."""
        ranked = tracker.sort_sessions_calories(state["sessions"])
        refresh_list(ranked)

    def filter_clicked():
        """Filter workouts by exercise name(ignores upper/lowercase)."""
        query = filter_entry.get().strip()
        if query == "":
            messagebox.showerror("Empty Search", "Type an exercise name first.")
            return

        matches = tracker.filter_sessions_exercise(state["sessions"], query)
        refresh_list(matches)
        if not matches:
            messagebox.showinfo("No Matches", f"No workouts found for '{query}'.")

    def show_all_clicked():
#Clear filter and show all logged workouts.
        filter_entry.delete(0, tk.END)
        refresh_list(state["sessions"])

    def set_target_clicked():
#Validate and save a new weekly calorie target."""
        raw = target_entry.get().strip()
        if raw == "":
            messagebox.showerror("Missing Target", "Enter a target number.")
            return

        try:
            goal = float(raw)
        except ValueError:
            messagebox.showerror("Invalid Target", "Please enter numbers only.")
            return

        if goal < 0:
            messagebox.showerror("Invalid Target", "Target cannot be negative.")
            return

        state["weekly_target"] = round(goal, 1)
        storage.save_data(state["sessions"], state["weekly_target"])
        target_entry.delete(0, tk.END)
        update_summary()
        messagebox.showinfo(
            " Target Saved",
            f"Weekly goal set to{state['weekly_target']}Kcal.",
        )

# Log a new workout
    add_box = tk.LabelFrame(window, text="Log Workout", padx=10, pady=10)
    add_box.pack(fill="x", padx=15, pady=10)

    tk.Label(add_box, text="Exercise:").grid(row=0, column=0, padx=5)
    choices = list(tracker.EXERCISE_RATES.keys())
    exercise_var = tk.StringVar(value=choices[0])
    tk.OptionMenu(add_box, exercise_var, *choices).grid(row=0, column=1, padx=5)

    tk.Label(add_box, text="Minutes (1-600):").grid(row=0, column=2, padx=5)
    mins_entry = tk.Entry(add_box, width=8)
    mins_entry.grid(row=0, column=3, padx=5)

    tk.Label(add_box, text="Effort (1-10):").grid(row=0, column=4, padx=5)
    effort_entry = tk.Entry(add_box, width=8)
    effort_entry.grid(row=0, column=5, padx=5)

    tk.Button(add_box, text="Add Workout", command=add_clicked).grid(
        row=0, column=6, padx=10
    )

# Filter, sort & weekly target
    tools_box = tk.LabelFrame(window, text="Filter, Sort & Goal", padx=10, pady=10)
    tools_box.pack(fill="x", padx=15, pady=5)

    tk.Label(tools_box, text=" Filter:").grid(row=0, column=0, padx=5)
    filter_entry = tk.Entry(tools_box, width=12)
    filter_entry.grid(row=0, column=1, padx=5)
    tk.Button(tools_box, text="Filter", command=filter_clicked).grid(
        row=0, column=2, padx=3
    )
    tk.Button(tools_box, text="Show all", command=show_all_clicked).grid(
        row=0, column=3, padx=3
    )
    tk.Button(tools_box, text="Sort by Calories", command=sort_clicked).grid(
        row=0, column=4, padx=8
    )
    tk.Label(tools_box, text=" Target(kcal:)").grid(row=0, column=5, padx=5)
    target_entry = tk.Entry(tools_box, width=8)
    target_entry.grid(row=0, column=6, padx=5)
    tk.Button(tools_box, text="Set Target", command=set_target_clicked).grid(
        row=0, column=7, padx=5
    )

# the workout table section
    list_box = tk.LabelFrame(window, text="Saved Workouts", padx=10, pady=10)
    list_box.pack(fill="both", expand=True, padx=15, pady=5)

    header = (
        f"{'No.':<4} {'Date':<12} {'Exercise':<10} "
        f"{'Min':<5} {'Effort':<16} {'Calories':<8}"
    )
    tk.Label(
        list_box, text=header, font=("Courier", 10, "bold"), anchor="w"
    ).pack(fill="x")

    workout_box = tk.Listbox(list_box, font=("Courier", 10), height=11)
    workout_box.pack(fill="both", expand=True, pady=5)

    tk.Button(list_box, text="Delete Selected", command=delete_clicked).pack(
        anchor="e"
    )
# Bottom Selection: Summary Stats
    stats_box = tk.LabelFrame(window, text="Summary & Progress", padx=10, pady=10)
    stats_box.pack(fill="x", padx=15, pady=10)

    summary_label = tk.Label(
        stats_box, text="", font=("Arial", 10), justify="left"
    )
    summary_label.pack(anchor="w")

    refresh_list(state["sessions"])
    window.mainloop()

if __name__ == "__main__":
    run_gui()