# File:
# C:\Users\Sav\Tech Stuff\PythonProjects\run_tracker\managers\run_manager.py

#  FYI >   THIS is the BRAINS, Business Logic it decides what to do, call Repositories, apply rules.

class RunManager:

    def __init__(self, run_repository):

        self.run_repository = run_repository


    def get_all_runs(self):

        return self.run_repository.get_all_runs()


    def get_run(self, run_id):

        #return self.run_repository.get_run_by_id(run_id)        ##???
        return self.run_repository.get_runnner_by_id(run_id)   # I think its this.

    def get_runs_for_runner(self, runner_id):
        #return self.run_repository.get_runs_by_runner(runner_id)
        return self.run_repository.get_runs_for_runner(runner_id)


    def create_run(self, run):  ####################################Uses run.py

        return self.run_repository.create_run(run)               #################


    def delete_run(self, run_id):

        return self.run_repository.delete_run(run_id)