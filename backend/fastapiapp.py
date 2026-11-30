from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datahandler import *
from datetime import datetime
from shemas import *
# Create api application 
app= FastAPI()

# Define a model for the data we want to send back to the client
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/projectsimdata")
def p_simdata():
    var = sqldatahandler.getprojectsimpledata()

    return var



# Modèle Pydantic pour valider les données


# Route POST pour ajouter un projet
@app.post("/project")
def add_project(project: Project):
        # Ajouter le projet dans la base de données
        project_id = sqldatahandler.addnewproject(project)

        return {
            "message": "Project added successfully!",
            "project_id": project_id
        }

#------------------------------------------------Archive ----------------------------
@app.get("/archive")
def get_archive():
      var = sqldatahandler.get_projects_from_archive()
      return var

@app.put("/add-project-to-archive")
def update_effects(project_id: Project_id):
      var = sqldatahandler.add_project_to_archive(project_id)
      return var
@app.put("/remove-project-to-archive")
def update_effects(project_id: Project_id):
      var = sqldatahandler.remove_project_from_archive(project_id)
      return var
#---------------------------------------------- Tasks --------------------

@app.get("/alltask")
def get_all_task(id:int):
      var = sqldatahandler.get_tasks(id)
      return var
@app.get("/taskinfo")
def get_task_info(task_id:int):
      var = sqldatahandler.get_task_info(task_id)
      return var

@app.post("/addtask")
def post_new_task(task_data: newtask):
      var = sqldatahandler.add_new_task(task_data)
      return var

@app.put("/updateeffects")
def update_effects(effects: new_effects_val):
      var = sqldatahandler.update_effects(effects)
      return var


#------------------subtask --------------------------

@app.get("/subtask")
def get_sub_task(task_id:int):
      var = sqldatahandler.get_subtasks(task_id)
      return var

@app.post("/add-new-sub-task")
def post_new_sub_task(subtask_data: newSubTask):
      var = sqldatahandler.add_new_subtask(subtask_data)
      return var


@app.delete("/deletesubtask")
def delete_sub_task(subtask_id: int):
      var = sqldatahandler.delete_subtask(subtask_id)
      return var