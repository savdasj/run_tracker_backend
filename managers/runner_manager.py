# File:
# C:\Users\Sav\Tech Stuff\PythonProjects\run_tracker\managers\runner_manager.py

#  FYI >   THIS is the BRAINS, Business Logic , it decides what to do, call Repositories, apply rules.

"""
This manager does not talk to the database directly.
It calls the repository.
This class seperates the API talking directly to the database, which did work but it becomes very MESSY later. This is why we add this manager layer.



"""

class RunnerManager:

    def __init__(self, runner_repository):
        """
        The manager receives the repository object.

        The repository knows how to talk to the database.
        The manager will call the repository.
        """

        self.runner_repository = runner_repository


    def get_runner(self, runner_id):
        """
        Get a single runner
        """

        return self.runner_repository.get_runner_by_id(runner_id)

    #ADDED AS A FIX FOR RETUNING RUNS TO REST API FOR A RUNNER WITH JUST ONE RUN, AS 
    #get_runner() was expecting a array and when runner only has one run, it returns just a 
    #single element '{ "runner_id": 4, "name": "Sav" }' and not an array as so..
    #[{ "runner_id": 4, "name": "Sav" }]
  
  #REPLACED WITH BELOW FUNCTION.............................
  #    def get_runs_for_runner(self, runner_id):
   #     runs = self.runner_repository.get_runs_by_runner_id(runner_id)

    #    return runs   # MUST ALWAYS be a list //NoTE ABOVE WE WERE RETURNING A SINGE JSON
                      # when REST wanted a map.. see file App.tsx
    #NOW REPLACED THIS WITH THE BELOW .. AS 'get_runs_for_runner()' does not exist in the repository,
    #'runner_repository.py'
    #NOTe in below we are calling get_runs_for_runner(runner_id)
  

    def get_runs_for_runner(self, runner_id):
        runs = self.runner_repository.get_runs_for_runner(runner_id)
        return runs



    def get_all_runners(self):

        return self.runner_repository.get_all_runners()


    def create_runner(self, runner):
        #return self.runner_repository.create_runner(runner)
      #  print(run.model_dump()) ############################################   DEBUG    ?
        return self.runner_repository.add_runner(runner) ################################################################################## ????


    def update_runner(self, runner_id, runner):

        return self.runner_repository.update_runner(runner_id, runner)


    def delete_runner(self, runner_id):

        return self.runner_repository.delete_runner(runner_id)