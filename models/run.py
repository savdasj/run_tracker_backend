# models/run.py

# DOMAIN MODEL CLASS
# #  This class represents a single running activity.
#     Each Run is linked to a Runner using runner_id.
#     """

#  FYI >     THIS IS THE DOMAIN LAYER, THIS REPRESENTS MY REAL BUSINESS OBJECTS. E.G. THIS OBJECT WILL REPRESENT A REAL RUN IN MY SYSTEM.

class Run:
    def __init__(self,runner_id,run_date,distance_km,run_minutes,run_seconds,run_id=None):
       """
      Constructor for Run object.

       run_id is optional because:
      - SQLite generates it when inserting
     - OR it is provided when reading from DB
    """
       self.id = run_id
       self.runner_id = runner_id             #link to Runner
       self.run_date = run_date
       self.distance_km = distance_km
       self.run_minutes = run_minutes
       self.run_seconds = run_seconds

    def __str__(self):
        return (
            f"Run(id={self.id}, runner_id={self.runner_id}, "
            f"date={self.run_date}, distance={self.distance_km}km, "
            f"time={self.run_minutes}m {self.run_seconds}s)"
    )




"""

class Run(BaseModel):              # Note for a Pydantic class, the contrsutor etc is created so we do not need to provdide the __init__ contructor__ etc... wed can if we really need to 
                                   # add spepficic logc/checks I think??
    
   # This class represents a single running activity.

   # Each Run is linked to a Runner using runner_id.
    

    id: int | None = None   # optional because DB generates it
    runner_id: int

    run_date: str           # keep simple for now (we can upgrade later)
    distance_km: float

    run_minutes: int
    run_seconds: int

    def __str__(self):
        return (
            f"Run(id={self.id}, runner_id={self.runner_id}, "
            f"date={self.run_date}, distance={self.distance_km}km, "
            f"time={self.run_minutes}m {self.run_seconds}s)"
        )





# from pydantic import BaseModel

"""