from pydantic import BaseModel
from typing import Optional

#  FYI >    These are for receiving data from FASTAPI and Validating the request/repsonse., They are NOT my Business Logic.

# API CLASSES LIKE HERE ARE FOR DEFNITION ONLY, Never Add Return,Db logic, cursor, SQl, repository code etc..
#Below used for REQUEST Validation. as pydantic will VALIDATE IT  ???????????????????   CHECK THIS..
class RunCreate(BaseModel):  #I have added this in main_api from before, can i remove it there???????????????????????????????????????????????
    runner_id: int
    run_date: str
    distance_km: float
    run_minutes: int
    run_seconds: int

#Used for RESPONSE Formatting.
class RunResponse(BaseModel):
    id: Optional[int]
    runner_id: int
    run_date: str
    distance_km: float
    #distance: float
    run_minutes: int
    run_seconds: int



"""
class Run:
    id: Optional[int]
    runner_id: int
    run_date: str
    distance_km: float
    run_minutes: int
    run_seconds: int
"""

"""
Was also in main_api.py , but it should not be there and is also duplicated here 
# RUN REQUEST MODEL -- NOTe   'RUN'  NOT ****RUNNER***
class RunCreate(BaseModel):  # *********** RUN    ***** NOT RUNNER
    runner_id: int
    run_date: str
    distance_km: float
    run_minutes: int
    run_seconds: int

"""

