# I acknowledge the use of Google AI Studio (Gemini, Google, https://aistudio.google.com/)
# to review my initial draft of cli.py and identify syntax, indentation, bracket/quote,
# and naming errors (tracked in GitHub Issue #2). I used that feedback to fix the bugs
# and test the corrected code myself.import main
import main
import storage
def show_sessions(sessions, heading=" All Workouts"):
    """print workouts in a neat table."""
    print(f"\n {heading} ")
    if not sessions:
        print(" No workouts logged yet.")
        return
    print(
        f"{'No.':<4} {'Date':<12} {'Exercise':<10} "
        f"{'Min':<5} {'Effort':<16} {'Calories':<8} "
        
    )
    print("-" *50)

    for i,s in enumerate(sessions, start=1):
        effort_info = f"{s['effort']} ({s['intensity']})"
        print(
            f"{i:<4} {s['date']:<12} {s['exercise']:<10} "
            f"{s['minutes']:<5} {effort_info:<16} {s['calories']:<8} "
        )

def ask_int(prompt, low, high):
    """keep asking until the user enters a whole numberin range."""
    while True:
        raw = input(prompt).strip()
        if raw =="":
            print(" Input cannot be blank.")
            continue

        try:
            num = int(raw)
        except ValueError:
            print(" Invalid input: please enter a whole number.")
            continue

        if low <=num <=high:
            return num
        
        print(f"pls enter a number from {low} to {high}.")

def ask_target():
    """Ask for a weekly Calorie goal(0 or higher)."""
    while True:
        raw=input(" Enter weekly calorie target (0 or higher):").strip()
        if raw == "":
            print("Target cannot be blank.")
            continue

        try:
            goal=float(raw)
        except ValueError:
            print("Please enter numbers Only.")
            continue
        if goal < 0:
            print("Target cannot be negative.")
            continue

        
        return round(goal, 1)
def pick_exercise():
#Let the user choose an exercise from the fixed dictionary.
    names=list(main.EXERCISE_RATES.keys())
    print("\nPick an exercise:")
    for i, name in enumerate(names, start=1):
        rate=main.EXERCISE_RATES[name]
        print(f" {i} .{name} ({rate} kcal/min)")

    choice=ask_int("choose number: ",1, len(names))
    return names[choice-1]

def add_workout(sessions, weekly_target):
    """ Collect workout detials, create the session, and save it."""
    exercise = pick_exercise()
    minutes = ask_int("Duration in minutes(1-600): ",1,600)
    effort = ask_int("Effort score (1-10): ", 1, 10)

    session = main.session_creation(exercise, minutes, effort)
    sessions.append(session)
    storage.save_data(sessions, weekly_target)

    print(
        f"\nSaved! {session['exercise']} for {session['minutes']} mins"
        f" ({session['intensity']}) = {session['calories']} kcal."
    )

def remove_workout(sessions, weekly_target):
     """ Show all workouts and delete the chosen one."""
     if not sessions:
            print("\nNothing to delete yet.")
            return

     show_sessions(sessions, "Delete a workout")
     choice = ask_int(
            f" Pick a number to delete (1-{len(sessions)}, or 0 to cancel): ",
            0,
            len(sessions),
        )

     if choice == 0:
            print("Cancelled.")
            return
        
     if main.delete_session(sessions, choice - 1):
        storage.save_data(sessions, weekly_target)
        print("Workout deleted.")


        
        
        
        

def show_summary(sessions, weekly_target):
    """Display summary stats and weekly target progress."""
    stats = main.stats_calculation(sessions)
    progress = main.calculate_target_progress(
        stats["total_calories"], weekly_target
    )

        

    print("\n---Summary Stats---")
    print(f"Total workouts  :{stats['count']}")
    print(f"Total calories  :{stats['total_calories']}kcal")
    print(f"Mean calories   :{stats['mean_calories']}kcal ")
    print(f"Median calories :{stats['median_calories']} kcal")
    print(f"Weekly target   :{weekly_target}kcal")
    print(f"Target Process  :{progress}% ")

def search_workouts(sessions): 
         """Filter workouts by exercise type(ignores upper/lowercase)."""
         query = input(" Type exercise name to search (e.g.running):").strip()
         if query == "":
             print(" Search cannot be blank.")
             return


         matches = main.filter_sessions_exercise(sessions,query)
         show_sessions(matches, f"Results for'{query}'")

def run_cli():
    """Run the main Cli menu until the user choose Exist."""
    sessions, weekly_target= storage.load_data()
    print("="*45)
    print(" WELCOME TO THE FITNESS TRACKER(CLINE)")
    print(" Track workouts,Calories & weekly goals.")
    print(" =" *45)

    while True:
        print("\n==MENU")
        print("1.Add workout")
        print("2. View all workouts")
        print("3. Delete a workout")
        print("4. view summary stats")
        print("5.Set weekly calorie target")
        print("6. View sorted by calories (High to low)")
        print("7.Filter by exercise")
        print("8. Exit")

        choice=ask_int("pick an option(1-8):", 1,8)

        if choice==1:
          add_workout(sessions,weekly_target)
        elif choice ==2:
         show_sessions(sessions)
        elif choice ==3:
         remove_workout(sessions,weekly_target)
        elif choice == 4:
            show_summary(sessions, weekly_target)
        elif choice==5:
         weekly_target =ask_target()
         storage.save_data(sessions,weekly_target)
         print(f" Target updated to {weekly_target} kcal")
        elif choice==6:
          ranked=main.sort_sessions_calories(sessions)
          show_sessions(ranked," workouts sorted out by calories")
        elif choice==7:
         search_workouts(sessions)
        elif choice ==8:
         storage.save_data(sessions,weekly_target)
         print("Saved.see you next time!")
         break


if __name__ == "__main__":
    run_cli()
                                      
                


         




        
        
          
        
            