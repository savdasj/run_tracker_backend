# database/runner_repository.py
# FYI > This  talks to the Database to INSERT RUNNER, FETCH RUNNER, UDATE RECORDS. ALONG WITH RUN_REPOSITORY.
#given a SLQLITE DB Ref

from models.run import Run
#from models.runner import Runner
from models.api_runner import RunnerCreate, RunnerResponse,Runner


class RunnerRepository:
    """
    This class handles all database operations related to Runner objects.

    It receives a database connection and performs SQL operations.
    """

    def __init__(self, database):
        """
        The repository receives the Database object.

        This gives us access to:
        - database.connection
        - database.cursor
        """

        self.db = database
        self.cursor = database.cursor

    def add_runner(self, runner):
        """
        Insert a Runner object into the database.
        """

        self.cursor.execute("""
        INSERT INTO runner (name, age, address, sex, dob)
        VALUES (?, ?, ?, ?, ?)
        """, (
            runner.name,
            runner.age,
            runner.address,
            runner.sex,
            runner.dob
        ))

        # Commit saves the data permanently
        self.db.connection.commit()

        # SQLite automatically generates the ID
        #runner.id = self.cursor.lastrowid
#        return runner
        runner_id = self.cursor.lastrowid

        return Runner(
            name=runner.name,
            age=runner.age,
            address=runner.address,
            sex=runner.sex,
            dob=runner.dob,
            #runner_id=runner_id
            id = runner_id
        )

        """
        main_api.py → receives request + returns response
        runner_repository.py → talks to DB + builds object
        models/runner.py → just data container
        """



    def get_all_runners(self):
        """
        Fetch ALL runners from the database
        and return them as a list of Runner objects.
        """

        self.cursor.execute("""
        SELECT id, name, age, address, sex, dob
        FROM runner
        """)

        rows = self.cursor.fetchall()

        runners = []

        for row in rows:
            runner = Runner(
                #runner_id=row[0],
                id=row[0],
                name=row[1],
                age=row[2],
                address=row[3],
                sex=row[4],
                dob=row[5]
            )
            runners.append(runner)

        return runners
    
    
        ##############
  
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
    

    def get_runner_by_id(self, runner_id):
        self.cursor.execute("""
        SELECT id, name, age, address, sex, dob
        FROM runner
        WHERE id = ?
    """, (runner_id,))

        row = self.cursor.fetchone()

        if row is None:
            return None

        return {
        "id": row[0],
        "name": row[1],
        "age": row[2],
        "address": row[3],
        "sex": row[4],
        "dob": row[5]
    }

    def delete_runner(self, runner_id):
        self.cursor.execute("""
        DELETE FROM runner WHERE id = ?
    """, (runner_id,))
        self.db.connection.commit()
        return {"message": "deleted"}
    
    """
    #JUST FOR A TEST
    def get_runs_by_runner_id(self, runner_id):
        print("HIT get_runs_by_runner_id:", runner_id) # this was to test if func was even being called..
        return [
        {"runner_id": runner_id, "distance": 5},
        {"runner_id": runner_id, "distance": 10}
    ]
    """