from database.database import Database
from database.runner_repository import RunnerRepository
from database.run_repository import RunRepository
from models.runner import Runner
from models.run import Run


def main():

    print("=== RUN TRACKER STARTED ===")

    # ----------------------------
    # SETUP DATABASE
    # ----------------------------
    db = Database()
    db.create_tables()

    runner_repo = RunnerRepository(db)
    run_repo = RunRepository(db)

    # ----------------------------
    # MENU LOOP
    # ----------------------------
    while True:

        print("1 - Add runner")
        print("2 - Add run")
        print("3 - View runs for runner")
        print("4 - View all runs")
        print("5 - View runner stats")
        print("6 - View all runners")
        print("0 - Exit")

        choice = input("Enter option: ")

        # ----------------------------
        # OPTION 1 - ADD RUNNER
        # ----------------------------
        if choice == "1":

            name = input("Name: ")

            # SAFE AGE INPUT
            while True:
                try:
                    age = int(input("Age: "))
                    if age <= 0 or age > 120:
                        print("Age must be between 1 and 120")
                    else:
                        break
                except ValueError:
                    print("Please enter a valid number")

            address = input("Address: ")
            sex = input("Sex (M/F): ")
            dob = input("DOB (YYYY-MM-DD): ")

            runner = Runner(name, age, address, sex, dob)
            saved_runner = runner_repo.add_runner(runner)

            print("Runner added:", saved_runner)

        # ----------------------------
        # OPTION 2 - ADD RUN
        # ----------------------------
        elif choice == "2":

            runner_id = int(input("Runner ID: "))
            run_date = input("Run date (YYYY-MM-DD): ")

            # SAFE DISTANCE INPUT
            while True:
                try:
                    distance_km = float(input("Distance (KM): "))
                    if distance_km <= 0 or distance_km > 200:
                        print("Distance must be between 0 and 200 KM")
                    else:
                        break
                except ValueError:
                    print("Please enter a valid number")

            # SAFE TIME INPUT
            while True:
                try:
                    run_minutes = int(input("Minutes: "))
                    if run_minutes < 0 or run_minutes > 300:
                        print("Minutes must be between 0 and 300")
                    else:
                        break
                except ValueError:
                    print("Please enter a valid number")

            while True:
                try:
                    run_seconds = int(input("Seconds: "))
                    if run_seconds < 0 or run_seconds >= 60:
                        print("Seconds must be between 0 and 59")
                    else:
                        break
                except ValueError:
                    print("Please enter a valid number")

            run = Run(runner_id, run_date, distance_km, run_minutes, run_seconds)
            saved_run = run_repo.add_run(run)

            print("Run added:", saved_run)

        # ----------------------------
        # OPTION 3 - RUNS BY RUNNER
        # ----------------------------
        elif choice == "3":

            runner_id = int(input("Enter runner ID: "))

            runs = run_repo.get_runs_by_runner(runner_id)

            if len(runs) == 0:
                print("No runs found for this runner")
            else:
                print(f"\nRuns for runner {runner_id}:")

                for r in runs:
                    print(r)

        # ----------------------------
        # OPTION 4 - ALL RUNS
        # ----------------------------
        elif choice == "4":

            runs = run_repo.get_all_runs()
            print("\n--- ALL RUNS (WITH NAMES) ---")

            for r in runs:
                runner = runner_repo.get_runner_by_id(r.runner_id)

            if runner:
                print(f"{runner.name} - {r.distance_km}km - {r.run_minutes}:{r.run_seconds}")
            else:
                print(f"Unknown runner - {r}")       

        # ----------------------------
        # OPTION 5 - RUNNER STATS
        # ----------------------------
        elif choice == "5":

            runner_id = int(input("Enter runner ID: "))

            stats = run_repo.get_runner_stats(runner_id)

            if stats is None:
                print("No runs found for this runner")
            else:
                print("\n--- RUNNER STATS ---")
                print("Total runs:", stats["total_runs"])
                print("Total distance:", stats["total_distance"], "km")
                print("Fastest time (sec):", stats["fastest_time_seconds"])
                print("Avg pace (sec/km):", round(stats["average_pace_sec_per_km"], 2))

        #
        elif choice == "6":

            runners = runner_repo.get_all_runners()
            print("\n--- ALL RUNNERS ---")

            for r in runners:
                print(r)


        # ----------------------------
        # EXIT
        # ----------------------------
        elif choice == "0":

            print("Exiting...")
            db.close()
            break

        else:
            print("Invalid option")


if __name__ == "__main__":
    main()