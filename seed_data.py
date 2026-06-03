from database.database import Database
from database.runner_repository import RunnerRepository
from database.run_repository import RunRepository
from models.runner import Runner
from models.run import Run

# WE USE THIS CODE ONLY TO POPULATE THE DATABASE...

def seed():

    print("=== SEEDING TEST DATA ===")

    # ----------------------------
    # SETUP DB
    # ----------------------------
    db = Database()
    db.create_tables()

    runner_repo = RunnerRepository(db)
    run_repo = RunRepository(db)

    # =========================================================
    # RUNNER 1 - RITA MODHVADIA
    # =========================================================
    rita = Runner(
        name="Rita Modhvadia",
        age=48,
        address="Peterborough",
        sex="F",
        dob="1977-11-19"
    )

    rita_saved = runner_repo.add_runner(rita)

    for i in range(10):

        run_repo.add_run(
            Run(
                runner_id=rita_saved.id,
                run_date=f"2026-05-{10+i}",
                distance_km=5 + (i * 0.2),
                run_minutes=25 - i,
                run_seconds=30
            )
        )

    # =========================================================
    # RUNNER 2 - REENA VAGH
    # =========================================================
    reena = Runner(
        name="Reena Vagh",
        age=40,
        address="London",
        sex="F",
        dob="1976-07-19"
    )

    reena_saved = runner_repo.add_runner(reena)

    for i in range(10):

        run_repo.add_run(
            Run(
                runner_id=reena_saved.id,
                run_date=f"2026-05-{10+i}",
                distance_km=4 + (i * 0.3),
                run_minutes=30 - i,
                run_seconds=20
            )
        )
# =========================================================
    # RUNNER 2 - Savdas Jetha
    # =========================================================
    savdas = Runner(
        name="Savdas Jetha",
        age=47,
        address="London",
        sex="M",
        dob="1978-11-14"
    )

    savdas_saved = runner_repo.add_runner(savdas)

    for i in range(10):

        run_repo.add_run(
            Run(
                runner_id=savdas_saved.id,
                run_date=f"2026-05-{10+i}",
                distance_km=4 + (i * 0.3),
                run_minutes=30 - i,
                run_seconds=20
            )
        )



    print("=== SEED COMPLETE ===")


if __name__ == "__main__":
    seed()