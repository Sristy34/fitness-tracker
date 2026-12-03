import main
import storage



def show_sessions(sessions, heading=Äll Workouts"):"
                  """print workouts in a neat table."""
                  print(f"\n---{heading}---")
    if not sessions:
        print("No workouts logged yet.")
        return
        print(
                  f"{'No. ":<4} {'Date':<12} {'Exercise':<10} "
                  f"{'Min' :<5} {Éffort':<16} {Çalories':<8}"
              )
        print("-"* 60)

        for i, s in enumerate(sessions, start=1):
            effort_info = f"{s['effort']} ({s[íntensity']})"
            print(f"{i:<4} {s['date']:<12} {s['exercise']:<10} "
                     ftes']:<5} {effort_info:<16} {s['calories']:<8}"
                 )
               print("-"* 60)


               for i, s in enumerate(sessions, start=1):
                    effort_info= f"{s['effort']} ({s[íntensity']})"
                    print(
                        f"{i:<4} {s ['date']:12} {s['exercise':<10}"
                                                      f"{s['minutes']:<5} {effort_info:<16} {s[çalories]:,8}"
                                                  
                    )                            
               

               def ask_int(prompt, low, high):
                     """Keep asking until the user enters a whole number in range."""
                     while True
                         raw=input(prompt).strip()
                         if raw== "":
                             print("Input cannot be blank.")
                             continue


                           try:
                             
                             num = int(raw)
                           except ValueError:
                             print("Invalid input: please enter a whole number. ")
                             continue

                            if low <=num <= high:
                             return num

                            print(f"please enter a number from {low } to {high}.")      

                       def ask_target():
                         """Ask for a weekly calorie goal (0 or higher). """
                         while True:
                          raw= input("Enter Weekly calorie target (0 or higher): ").strip()
                          if raw =="" :
                            print ("Target cannot be blank.")
                            continue

                           try:
                             goal= float(raw)
                            except ValueError:
                              print("Please enter numbers only. ")

                            if goal < 0:
                              print(""Target Cannot be negative. ")
                              continue

                            return round(goal, 1)

                          def pick_exercise():
                            """Let the user choose an exercise from the fixed dictionary."""
                               names= list(main.Exercise_Rates.keys())
                               print("\nPick an Exercise: ") 
                               for i, name in enumerate(names, start =1):
                                     rate= main.EXERCISE_RATES[name]
                                     print(f" {i}. {name} {rate} kcal/min)")

                                choice =ask_int("choose number: ", 1, len(names))  
                                return names[choice-1]

                           def add_workout(sessions, weekly_target):
                             """collect workout details, create the session , and save it"""
                              exercise = pick_exercise()
                              minutes=ask-int("Duration in minutes (1-600): ",1, 600)
                              effort=ask_int("Effort Score(1-10): "", 1, 10)

                              session = main.session__creation(exercise, minutes, effort)
                              sessions.appendO(session)
                              storage.save_sessions(sessions, weekly_target)

                              print(
                              f"\nSaved! {session['exercise']} for {session['minutes']}mins"
                              f"\({session['intensity']})={session['calories'çalories']}kcal.""
                              )


                            def remove_workout(sessions, weekly_target):
                              """show all workouts and delete the chosen one."""
                            if not sessions:
                            print("\nNothing to delete yet.")
                            return


                            show_sessions(sessions, "Delete a Workout")
                            choice = ask_int(
                               f"Pick a number to delete(1-{len(sessions)}, or 0 TO cancel): ",
                            0,
                            len(sessions),
                            )

                            if choice ==0:
                               print("Cancelled.")
                               return

                            if main.delete_session(sessions, choice-1):
                                storage.save_data(sessions,weekly_target)
                                print("Workout deleted.")

                            def show_summary(sessions, weekly_target):
                                """Display summary stats and weekly target progress."""
                                progress= main.calculate_target_progress(
                                  stats["total_calories"],weekly_target
                                )

                                print("\n---Summary stats---" )
                                print(f"Total workouts : {stats['count']}")
                                print(f"Total minutes : {stats['total_minutes']}")
                                print(f"Total calories : {stats['total_calories']}kcal")
                                print(f"Mean calories : {stats['mean_calories']}kcal")
                                print(f" Mediancalories : {stats['median_calories']}kcal")
                                print(f"Weekly target :{weekly_target}kcal")
                                print(f"Target progress :{progress}%")

                            def search_workoouts(sessions):
                              "Filter workouts by exercise type (ignores upper/lowercase)."""
                             query=input("Type exercise name to search(e.g. running):").strip()
                             if query== "" :
                               print( "Search cannot  be blank.")
                               return


                            matches=main.filter_sessions_exercise(sessions,query)
                            show_sessions(matches, f"Results for '{query}'")


                          def run_cli()
                             "Run the main CLI menu until the user chooses Exit."""
                            sesssions,weekly_target = storage.load_data()
                            print("welcome to your Fitness Tracker!")

                            while True:
                              print("\n===MENU===")
                              Print("1.Add workout")
                              print("2.View all workouts")
                              print("3. Delete a workout")
                              print("4.View summary stats")
                              print("5. Set weekly calorie target")
                              print("6.View sorted by calories (High to Low)")
                              print("7.Filter by exercise")
                              print("8 . Exit")

                            choice=ask_int("pick an option (1-8): ", 1,8)

                            if choice ==1:
                              add_workout(sessions, weekly_target)
                            elif choice==2:
                              show_sessions(sessions)
                             elif chooice ==3:
                               remove_workout(sessions,weekly_target)
                             elif choice ==5:
                               weekly_target = ask_target()
                               storage.save_data(sessions,weekly_target)
                               print(f"Target updated to {weekly_target}kcal.")
                             elif choice=6=:
                               ranked= main.sort_sessions_calories(sessions) 
                               show_sessions(ranked, " Workouts Sorted by Calories")
                             elif choice=7:
                              search_workouts(sessions)
                             elif choice=8:
                              storage.save_data(sessions,weekly_target)
                              print("Saved. See you next time!")
                              break

                             if_name_ =="_main_" :
                               run_cli()                            




                   }]}"
                        
                                    
                                )
                                and

                            )    
                            )  

                              
                              
                              
                              )

                                                                                                                                                                                                                                                                                                                                                                                                                                                                             return goal
