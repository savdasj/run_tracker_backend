# ==========================================
# RUN TRACKER REST API ENTRY POINT
# ==========================================

# FastAPI is the web framework we are using
# It allows us to build REST APIs easily
from fastapi import FastAPI        #FASTAPI is a framework used TO BUILD a RESTAPI.
                                   #so think of it as RESTAPI is a architecture style, and FASTAPI is the tool used to implement it. 
from database.database import Database
from database.runner_repository import RunnerRepository
from database.run_repository import RunRepository
from pydantic import BaseModel    # This is used for automatic convert date etc to the type it is degined as, note we do not need to declare types in Python but you can enforce it.
                                    #e.g. name: str,age:int etc

# NOW WE ARE ADDING THE ADDTIONAL MANAGER LAYER, AS at the moment we have our API talking directly to the database layer,
# this does work but GETS MESSY, so these runmanagers are to seperate out the concerns. 
from managers.runner_manager import RunnerManager
from managers.run_manager import RunManager

from database.runner_repository import RunnerRepository
from database.run_repository import RunRepository
from database.database import Database
from models.api_runner import RunnerCreate, RunnerResponse,Runner
from models.api_run import RunCreate, RunResponse

#from models.runner import Runner
from models.run import Run
#FOR REACT (ComponentysSTUFF
from fastapi.middleware.cors import CORSMiddleware   #CORS Security needs to be enabled here for our FAST_API.

# ----------------------------------------
# REQUEST MODEL (what API expects)
# ----------------------------------------

"""
# Note also that is you use a Pydantic model, then the object created from this would be Serializable, as FASTAPI would convert it.
# BUT............... If you sued a plain Java Object then the object would FAIL serialization UNLESS YOU DEFINE a Response Mpdel.
class RunnerCreate(BaseModel):  #NOT SAME AS I HAVE NOW ADDED TO api_run.py ?????????????????????????????????????????????????????????????????
    name: str
    age: int
    address: str
    sex: str
    dob: str            #THIS PYDANTIC MODEL WILL BE USED FOR JSON VALIDATION, API REQUESTS, SWAGEGR DOCS


  ####   THIS HAS BEEN ADDED TO api_runner.py and imported in, so we have removed it from here.  
"""



"""
    FOR Pydantic base model Class Runner above here..
    IN DATABASE FILE THE TABLE FOR THIS IS DEFINED AS

        # RUNNER TABLE
        
        CREATE TABLE IF NOT EXISTS runner (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            age INTEGER,
            address TEXT,
            sex TEXT,
            dob TEXT
                )

                

    BELOW IN THIS FILE WHERE THE Pydantic base model ENDPOINT is defined in the runner_repository.py file for the function..
    @app.get("/runners/{runner_id}")
    def get_runner(runner_id: int):
    return run_repo.get_runner_by_id(runner_id)
    
ABOVE here where the function is called in runner_repository.py

 self.cursor.execute(
        SELECT id, name, age, address, sex, dob
        FROM runner
        WHERE id = ?  <<<<<<<<<<<<<<<<<<<< note 'id' not runner_id.
        , (runner_id,))  

        row = self.cursor.fetchone()

        if row is None:
            return None

        return Runner(
            id=row[0],               <<<<<<<<<<<<<<<<<<<< note 'id' not runner_id.
            name=row[1],
            age=row[2],
            address=row[3],
            sex=row[4],
            dob=row[5]
        )

    """


#ALL  @  are DECORATORS and used for Endpoints ROUTE e.g.  app.get("/runs");def get_runs():..

# Create the FastAPI application object
# This is the main "web server" object
#Create DB Connections

app = FastAPI()   #This creates our application server.  Note this initialises FASTAPI iimported into this file. 
                   # We then RAN this as a WEBSERVICE using  >>>    uvicorn main_api:app --reload
                   #    main_api = file name  ,  app = 
# ----------------------------------------
# DATABASE CONNECTION
# ----------------------------------------
db = Database()

# =========================
# 2. REPOSITORY LAYER
# =========================

# STEP 2: Create repositories (they talk to DB)
runner_repository = RunnerRepository(db)
run_repository = RunRepository(db)

# =========================
# 3. MANAGER LAYER (NEW)
# =========================
# STEP 3: Create managers (business logic layer)
runner_manager = RunnerManager(runner_repository)
run_manager = RunManager(run_repository)

##runner_repo = RunnerRepository(db)
##run_repo = RunRepository(db)










# #############   ENDPOINTS  ################
# ------------------------------------------------
# HOME ENDPOINT
# ------------------------------------------------
# This function runs when someone visits:
# http://localhost:8000/
@app.get("/")                  #means if someone sends a GET request then run this function.
def home():

    # APIs normally return JSON
    return {
        "message": "Run Tracker API is running"
    }

# ------------------------------------------------
# GET ALL RUNNERS
# ------------------------------------------------
###runner_repo = RunnerRepository(db)
@app.get("/runners")
def get_runners():

    runners = runner_repository.get_all_runners() ################################################################CODE UPDATE / BUGs FIX
#runner_repository
    result = []

    for r in runners:
        result.append({
            #"id": r.id,
            #"runner_id": r.runner_id,
            "runner_id": r.id,
            "name": r.name,
            "age": r.age,
            "address": r.address,
            "sex": r.sex,
            "dob": r.dob
        })

    return result   #Here FASTAPI automatically converts this LIST OR DICTIONARYS   '({})' we have here into JSON and sends it as a HTTP Response.
                    #This hapends because FASTAPI uses Starlette underneath which creates JSOBResonse automatically.




# ------------------------------------------------
# CREATE RUNNER
# ------------------------------------------------

############   RPEPLACED THIS TO AS HERE WE HAVE HERE IS OUR API TALKING DIRECTLY TO REPOSITORY. WE ARE NOT USING THE MANAGER LAYER
#  BELOW OUR API IS DOING BUSINESS LOGIC WORK, this is NOT an API responsabilty in a CLEAN Architecture.
#API  should ONLY ...  Receive Request, Call MANAGER, Return Result.
# MANAGER should ....  Call Repository, Process Logic, return Result in a Structured Form.
"""
@app.post("/runners")
def create_runner(runner: RunnerCreate):   #RunnerCreate is the REQUESTAPI MODEL We create at the top of this class, that defines the data types here.
    new_runner = runner_repo.add_runner(runner)  #runner_repo DB used to sends JSON, to add_runner() method.
                                                 #FASTAPI converts it into a RunnerCreate object, we pass it to teh repository add_runner().
    #return {                                     #FASTAPI returns JSON   {"message":Runner created",, "runner_id":4 }
    #    "message": "Runner created",
    #    "runner_id": new_runner.id
    #}

    return {
        "message": "Runner created",           
        "runner_id": new_runner.runner_id
    }
"""
#runner_repo = RunnerRepository(db)
#run_repo = RunRepository(db)


 #REPLACED with below...  
#@app.post("/runners")
#def create_runner(runner: Runner):
#        return runner_manager.create_runner(runner)
#####################################################################################################
@app.post("/runners", response_model=RunnerResponse)           # RunnerResponse is the base model I created in api_runner.py
def create_runner(runner: RunnerCreate):                     #RunnerCreate is the base model I created in the api_runner.py
    
    return runner_manager.create_runner(runner)


# ------------------------------------------------
# CREATE RUN
# ------------------------------------------------


"""
--REMOVED AS  new_run is a Dcitionary not an object, so new_run.id should be ... new_run["id"]
@app.post("/runs")
def create_run(run: RunCreate):

    new_run = run_repo.add_run(run)

    return {
        "message": "Run created",
        "run_id": new_run.id
    } 
        """

"""
#REPLACED WITH BELOW TO use a Manager between the API and the MODEL to seperate out the responsabilties 
@app.post("/runs")
def create_run(run: RunCreate):
    return run_repo.add_run(run)

"""
#HERE USING A MANAGER FOR SEPERATION OF DUTIES/CONCERNS SO APPLICATIOPN IS EASIER TO MANAGE/SCALE etc.
#@app.post("/runs")
#def create_run(run: Run):                    ### This breaks now as RUN is a domain class, NOT a Pydantic model. API cannot validate, parse to JSON or generate docs for it.
#    return run_manager.create_run(run)    
#
#                                 **** REPLACED WITH BELOW TO USE PYDANTIC CLASS/TYPE  ********************** ###################################  BELOW TO MANAGE 'RUN' object,

@app.post("/runs", response_model=RunResponse)  #THIS W
def create_run(run: RunCreate):                           #RunCreate is the rewquest body type, Input validation., Tells FASTAPI incoming JSON must match the RunCreat Pydentic model.
    return run_manager.create_run(run)          #this API layer delegates the work to the manager. MANAGER HERE, converts RUNCREATE object to DOMAIN RUN object, call the repository, return the Created RUN.








# ------------------------------------------------
# GET ALL RUNS
# ------------------------------------------------

@app.get("/runs")
def get_runs():

    #runs = run_repo.get_all_runs()
    runs = run_repository.get_all_runs()

    result = []

    for r in runs:
        result.append({
            #"id": r.id,
            "runner_id": r.runner_id,
            #"runner_id": r.runner_id,
            "date": r.run_date,
            "distance_km": r.distance_km,
            "time": f"{r.run_minutes}m {r.run_seconds}s"
        })

    return result



# ------------------------------------------------
# GET RUNS BY RUNNER
# ------------------------------------------------

#runner_repo = RunnerRepository(db)
#run_repo = RunRepository(db)



"""
Replaced with below, to add a maanger.

@app.get("/runs/runner/{runner_id}")
def get_runs_for_runner(runner_id: int):
    runs = run_repo.get_runs_by_runner(runner_id)
    result = []

    for r in runs:
        result.append({
            #"id": r.id,
            "runner_id": r.runner_id,
            "date": r.run_date,
            "distance_km": r.distance_km,
            "time": f"{r.run_minutes}m {r.run_seconds}s"
        })

    return result
"""
#run_manager = RunManager(run_repository)


###REPLACING TO FIX ISSUE WITH REACT NOT BEING ABLE TO DISPLAY A SINGLE ENTRY JSON AS IT EXPECTS AN [][] ARRAY./
@app.get("/runs/{runner_id}")
def get_runs_for_runner(runner_id: int):
   # return run_manager.get_runs_by_runner(runner_id)
    return run_manager.get_runs_for_runner(runner_id)

    ##SEE BELOW REPLACEMENT
 #      NOT DONE AS ABOVE METHOD LOOKS OK< NOT IMPACTINFG REACT BUG I THOUGH IT WAS.



#runner_repo = RunnerRepository(db)
#run_repo = RunRepository(db)
                       #when used with my ID 4..
                       # got back { "runner_id":4, "name:"sav"}
                       #When ran from REACT front end, it expected an array.

## NOTE below API are talking directly to the database layer.

"""
#!!  Replaced with MANAGER BELOW

@app.put("/runners/{runner_id}") 
def update_runner(runner_id: int, runner:RunnerUpdate):
    return run_repo.update_runner(runner_id, runner)
"""
@app.put("/runners/{runner_id}")
def update_runner(runner_id: int, runner: Runner):
    return runner_manager.update_runner(runner_id, runner)

#runner_repo = RunnerRepository(db)
#run_repo = RunRepository(db) 
"""
# REPLACED WITH MANAGER BELOW ....

@app.delete("/runners/{runner_id}")
def delete_runner(runner_id: int):
    return run_repo.delete_runner(runner_id)
"""

@app.delete("/runners/{runner_id}")
def delete_runner(runner_id: int):
    return runner_manager.delete_runner(runner_id)

#runner_repo = RunnerRepository(db)
#run_repo = RunRepository(db)

#'###   @app.get("/runners/{runner_id}")
#####   def get_runner(runner_id: int):
####    return runner_repo.get_runner_by_id(runner_id)
#replaced with below
#  Note: FASTAPI 
@app.get("/runners/{runner_id}")
def get_runner(runner_id: int):
   return runner_manager.get_runner(runner_id)   #NOW CHANGED ABOVE TO THIS, access through the Manager.
   

@app.get("/runners")
def get_all_runners():
    return runner_manager.get_all_runners()

"""
Why Python objects convert easily

JSON is basically the same structure as Python data types.

Python	JSON
dict	object
list	array
str	string

"""


"""
OTHER RESPONSE TYPES

Uses orjson, which is faster than Python's built-in JSON.

Quick Summary
Response Type	Used For
JSONResponse	APIs returning data
PlainTextResponse	simple text
HTMLResponse	web pages
FileResponse	downloads
StreamingResponse	large streams
RedirectResponse	redirects
ORJSONResponse	high-performance JSON


"""
###  BELOW TESTING  EXTRA FUNCTIONS## STATS ENDPOINT
"""
GET /runners/{runner_id}/statistics
which calculates:

Total runs
Total distance
Average pace
Fastest run



#runner_repo = RunnerRepository(db)
#run_repo = RunRepository(db)


"""
# I HAVE ADDED BELOW  MYSEELF AS TRYING ALONE WITHOUT LLM...
#@app.get("/runners/{runner_id}/statistics")     #python FASTAPI Valid code without a body. URL = /runners, GET handles the HTTP, returns JSON/HTML/templates??
#def get_runner(runner_id: int):
#    return run_repo.get_runner(runner_id)

##REACT STUFF 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  #REACT is on port 5174 now.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)