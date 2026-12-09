# I acknowledge the use of Google AI Studio (Gemini, Google, https://aistudio.google.com/)
# to review drafts of my code and provide feedback on syntax, indentation, typing errors,
# and program logic. All code was written and corrected by me.from datetime import date
from datetime import date
import os
import unittest

import main
import storage

class TestFitnessTracker(unittest.TestCase):
    #Test core calculations, stats, sorting, filtering, and JSON storage.#

    def test_intensity_levels(self):
        self.assertEqual(main.get_intensity(2), ("Easy", 0.8))
        self.assertEqual(main.get_intensity(5), ("Medium",1.0))
        self.assertEqual(main.get_intensity(9), ("Well Done",1.2))

        with self.assertRaises(ValueError):
            main.get_intensity(0)
        with self.assertRaises(ValueError):
            main.get_intensity(11)

    def test_calories_calculation(self):
        #Running =10.0kcal/min; effort 5 -> Medium (1.0)
        self.assertEqual(main.calories_calculation("Running",30,5),300.0)
        #cycling = 8.0kcal/min; effort 9 -> Well Done (1.2) 
        self.assertEqual(main.calories_calculation("Cycling",20,9),192.0)

    def test_session_creation_and_delete(self):
        today = date.today().strftime("%Y-%m-%d")
        session =main.session_creation("Walking" , 20, 4)


        self.assertEqual(session["date"], today)
        self.assertEqual(session["intensity"], "Medium")
        self.assertEqual(session["calories"], 90.0)

        sessions = [session]
        self.assertFalse(main.delete_session(sessions,5))
        self.assertTrue(main.delete_session(sessions,0))
        self.assertEqual(len(sessions), 0)

    def test_stats_and_zero_target(self):
        empty_stats =main.stats_calculation([])
        self.assertEqual(empty_stats["count"],0)
        self.assertEqual(empty_stats["total_calories"], 0.0)

        sample = [
            {"minutes":30, "calories":300.0},
            {"minutes":20, "calories":100.0},
            {"minutes":10, "calories":200.0},

        ]

        stats = main.stats_calculation(sample)
        self.assertEqual(stats["total_minutes"],60)
        self.assertEqual(stats["total_calories"],600.0)
        self.assertEqual(stats["mean_calories"],200.0)
        self.assertEqual(stats["median_calories"],200.0)

        #Target =0 must return 0.0 without crashing
        self.assertEqual(main.calculate_target_progress(600.0,0), 0.0)
        self.assertEqual(main.calculate_target_progress(500.0,1000.0), 50.0)

    def test_sort_and_filter(self):
        sessions =[
            {"exercise": "Walking", "calories": 90.0},
        {"exercise": "Running", "calories": 360.0},
        {"exercise": "Cycling", "calories": 200.0},
        ]
        ranked= main.sort_sessions_calories(sessions)
        self.assertEqual(ranked[0]["exercise"], "Running")
        self.assertEqual(ranked[-1]["exercise"], "Walking")

        matches = main.filter_sessions_exercise(sessions, "Running")
        self.assertEqual(len(matches),1)
        self.assertEqual(matches[0]["exercise"], "Running")

    def test_storage_save_load_and_empty_json(self):
        test_file = "temp_test_workouts.json"

        #Missing file should return empty defaults safely
        if os.path.exists(test_file):
            os.remove(test_file)
        sessions, target = storage.load_data(test_file)
        self.assertEqual(sessions, [])
        self.assertEqual(target, 0.0)     

        #Save and load back real data
        sample = [{"exercise": "Running", "calories": 300.0}]
        self.assertTrue(storage.save_data(sample, 150.0 , test_file))
        loaded_sessions, loaded_target = storage.load_data(test_file)
        self.assertEqual(loaded_sessions, sample)
        self.assertEqual(loaded_target, 150.0)

        #Empty/broken JSON file should not crash
        with open(test_file, "w", encoding ="utf-8")as file:
            file.write("")
        broken_sessions, broken_target = storage.load_data(test_file)
        self.assertEqual(broken_sessions, [])
        self.assertEqual(broken_target, 0.0)

        os.remove(test_file)


if __name__ == "__main__":
    unittest.main(verbosity=2)  


                
                


        