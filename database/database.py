# database/database.py

# SQLite is included with Python, so we do not need to install anything so far as Databases go.
# It creates a simple file-based database.

import sqlite3


class Database:
    """
    This class is responsible for connecting to the SQLite database
    and creating our tables if they do not exist.
    """

    def __init__(self, db_name="runs.db"):
        # This creates (or opens) a SQLite database file.
        ##self.connection = sqlite3.connect("runs.db") --changed to below as Uvicorn Web Server (see main_api.py) uses mulitple threads, and SQLite by default blocks this for safety.
        self.connection = sqlite3.connect(db_name,check_same_thread=False)  #Here we now tell SQLite to allow multiple threads to access this database connection.

        # Cursor allows us to execute SQL commands.
        #self.cursor = self.connection.cursor()
        self.cursor = self.connection.cursor()

    def create_tables(self):
        """
        Create the tables for our application.
        """

        # RUNNER TABLE
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS runner (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            address TEXT,
            sex TEXT,
            dob TEXT
        )
        """)

        # RUN TABLE
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS run (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            runner_id INTEGER,
            run_date TEXT,
            distance_km REAL,
            run_minutes INTEGER,
            run_seconds INTEGER,
            FOREIGN KEY (runner_id) REFERENCES runner(id)   
        )
        """)
        #FOREIGN KEY (runner_id) REFERENCES runner(id)   -- this line anbove in or SQL now means every run must belong to a valid runner. This ENFORCES THE RELANTIONSHIP.

        # Save changes to the database file
        self.connection.commit()

    def close(self):
        """
        Close the database connection.
        """
        self.connection.close()


# NOTE ABOUT IDs
#
# We are using AUTOINCREMENT integers because they are simple and work well
# with SQLite.
#
# In larger distributed systems we might instead use UUIDs (Universally
# Unique Identifiers). UUIDs are better when multiple systems create records
# independently because they avoid ID collisions across databases.