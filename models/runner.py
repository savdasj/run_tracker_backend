# models/runner.py


#  FYI >     THIS IS THE DOMAIN LAYER, THIS REPRESENTS MY REAL BUSINESS OBJECTS. E.G. THIS OBJECT WILL REPRESENT A REAL RUNNER IN MY SYSTEM.

class Runner:
    """
    This class represents a runner (a person who performs runs).

    It is a simple data object that holds runner information.
    Later we will save objects of this class into the database.
    """
    # THIS IS THE DOMAIN MODEL..SO THIS DOMEAIN MODEL TRUSTS DATA IS ALREADY CORRECT BY THE TIME IT ARRIVES HERE, SO DOES NOT VALIDATE INPUT, IT IS USED INTERNALLY.
    # THE PYDANTIC MODEL, OUT 'RUNNERCREATE(baseModel)' ,'RunCreate(BaseModel)' Etc, VALIDATE THE INPUT, PROTECTS OUR SYSTEM FROM BAD DATA, USED AT THE BOUNDARY(API).

    def __init__(self, name, age, address, sex, dob, id=None):
        """
        Constructor method.

        This runs when we create a new Runner object.

        runner_id is optional because:
        - When we create a new runner the database will generate the ID.
        - When we READ AN EXISTING runner FROM the database it will already have an ID.
        """

        #self.runner_id = runner_id
        self.id = id
        self.name = name
        self.age = age
        self.address = address
        self.sex = sex
        self.dob = dob

    def __str__(self):  #console output only, does not affect API responses, JSON, or DB operations.
        """
        This defines how the object prints when we use print().
        """

        #return f"Runner(id={self.id}, name={self.name}, age={self.age}, address={self.address}, sex={self.sex}, dob={self.dob})" #SEE BELOW UPDATE TO First Argument.
        return f"Runner(id={self.id}, name={self.name}, age={self.age}, address={self.address}, sex={self.sex}, dob={self.dob})"


"""
Pydantic automatically creates the constructor.
Instead of this below manually entering..
def __init__(self, name, age, address, sex, dob, runner_id=None):
Pydantic handles it automatically using the typed fields.

SO e.g. below will no workl.

runner = Runner(
    name="John",
    age=35,
    address="London",
    sex="M",
    dob="1989-01-01"
)
"""

"""

from pydantic import BaseModel
from typing import Optional




Note below RUNNER class commented out as we want to make it Pydantic




class Runner(BaseModel):
   
    This class represents a runner (a person who performs runs).

    It is used by FastAPI to:
    - validate incoming data
    - generate API schemas
    - serialize responses
   

    # runner_id is optional because the database creates it
    runner_id: int | None = None

    name: str
    age: int
    address: str
    sex: str
    dob: str


    def __str__(self):
        
        This defines how the object prints when we use print().
        This is only for debugging or console output.
        

        return (
            f"Runner(runner_id={self.runner_id}, "
            f"name={self.name}, age={self.age}, "
            f"address={self.address}, sex={self.sex}, dob={self.dob})"
        )



"""