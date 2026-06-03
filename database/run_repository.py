# database/run_repository.py

# FYI > This  talks to the Database to INSERT RUN, FETCH RUN, UDATE RECORDS. ALONG WITH RUNNER_REPOSITORY.
#given a SLQLITE DB Ref

from models.run import Run
from models.runner import Runner
from models.api_runner import RunnerCreate, RunnerResponse
from models.api_run import RunCreate, RunResponse




class RunRepository:
    """
    Handles all database operations for Run objects.
    """

    def __init__(self, database):
        self.db = database
        self.cursor = database.cursor

    #def add_run(self, run: RunCreate): #note here I have added a type InputMODEL i called 'RunCreate', see file main_api.py.
    def add_run(self, run):
        self.cursor.execute(
            """
            INSERT INTO run (runner_id, run_date, distance_km, run_minutes, run_seconds)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                run.runner_id,
                run.run_date,
                run.distance_km,
                run.run_minutes,
                run.run_seconds
            )
        )

        #self.connection.commit()
        self.db.connection.commit()
        run_id = self.cursor.lastrowid

        return {
            "id": run_id,
            "runner_id": run.runner_id,
            "run_date": run.run_date,
            "distance_km": run.distance_km,
            "run_minutes": run.run_minutes,
            "run_seconds": run.run_seconds
        }



    
    def get_runs_for_runner(self, runner_id):
        """
        Return all runs belonging to a specific runner.
        """

        self.cursor.execute("""
        SELECT id, runner_id, run_date, distance_km, run_minutes, run_seconds
        FROM run
        WHERE runner_id = ?
        """, (runner_id,))

        rows = self.cursor.fetchall()

        runs = []

        for row in rows:
            run = Run(
                run_id=row[0],
                runner_id=row[1],
                run_date=row[2],
                distance_km=row[3],
                run_minutes=row[4],
                run_seconds=row[5]
            )
            runs.append(run)

        return runs
    

    def get_all_runs(self):
        """
        Return all runs stored in the database.
        """

        self.cursor.execute("""
        SELECT id, runner_id, run_date, distance_km, run_minutes, run_seconds
        FROM run
        """)

        rows = self.cursor.fetchall()

        runs = []

        for row in rows:
            run = Run(
                run_id=row[0],
                runner_id=row[1],
                run_date=row[2],
                distance_km=row[3],
                run_minutes=row[4],
                run_seconds=row[5]
            )
            runs.append(run)

        return runs
    

    def get_runner_stats(self, runner_id):
        """
        Calculate stats for a single runner:
        - total runs
        - total distance
        - fastest run
        - average pace (simple)
        """

        runs = self.get_runs_by_runner(runner_id)

        if len(runs) == 0:
            return None

        total_runs = len(runs)
        total_distance = 0
        fastest_time_seconds = None

        for r in runs:

            # convert run time into total seconds
            run_seconds = (r.run_minutes * 60) + r.run_seconds
            total_distance += r.distance_km

            # fastest run check
            if fastest_time_seconds is None or run_seconds < fastest_time_seconds:
                fastest_time_seconds = run_seconds

        # average pace (simple version: seconds per km)
        avg_pace = fastest_time_seconds / total_distance if total_distance > 0 else 0

        return {
            "total_runs": total_runs,
            "total_distance": total_distance,
            "fastest_time_seconds": fastest_time_seconds,
            "average_pace_sec_per_km": avg_pace
    }


    
    def update_runner(self, runner_id, runner):
        self.cursor.execute("""
            UPDATE runner
            SET name=?, age=?, address=?, sex=?, dob=?
            WHERE id=?
        """, (
            runner.name,
            runner.age,
            runner.address,
            runner.sex,
            runner.dob,
            runner_id
        ))

        self.db.connection.commit()

        return self.get_runner_by_id(runner_id)
    
    def delete_runner(self, runner_id):
        self.cursor.execute("""
        DELETE FROM runner
        WHERE id = ?
    """, (runner_id,))

        self.db.connection.commit()

        return {"message": "Runner deleted", "id": runner_id}
    
    
    # def create_run(self, run):
    #     cursor = self.db.cursor
    #     cursor.execute(
    #     """
    #     INSERT INTO run(runner_id, distance_km, run_minutes, run_seconds)
    #     VALUES(?,?,?,?)
    #     """,
    #     (
    #         run.runner_id,
    #         run.distance_km,
    #         run.run_minutes,
    #         run.run_seconds
    #     )
    # )

    #     self.db.connection.commit()

    #     run.id = cursor.lastrowid
    #     return run

    def create_run(self, run):
        cursor = self.db.cursor

        cursor.execute(
        """
        INSERT INTO run(runner_id, distance_km, run_minutes, run_seconds)
        VALUES(?,?,?,?)
        """,
        (
            run.runner_id,
            run.distance_km,
            run.run_minutes,
            run.run_seconds
        )
    )

        self.db.connection.commit()

        return RunResponse(
            id=cursor.lastrowid,
            runner_id=run.runner_id,
            run_date=run.run_date,
            distance_km=run.distance_km,
            run_minutes=run.run_minutes,
            run_seconds=run.run_seconds
    )

    
#     def create_run(self,run):
#         cursor = self.db.cursor
#         cursor.execute(
#             """
#             INSERT INTO runs(runner_id, distance, time)
#             VALUES(?,?,?)
#             """,
#             (run.runner_id, run.distance. run.time)
# #            (run.runner_id, run.distance_km. run.time)
#         )

#         self.db.commit()

#         run.id = cursor.lastrowid
#         return run
        
