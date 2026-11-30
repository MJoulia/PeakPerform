from pydantic import BaseModel
from datetime import datetime
class Project(BaseModel):
    project_title: str
    project_description: str
    project_deadline: datetime


class newtask(BaseModel):
    task_title: str
    task_desc: str
    project_id : int
    qualification: float
    workenv: float
    quality: float
    leadtime: float
    capacity: float
    economic: float
    independance: float
    capital: float

class new_effects_val(BaseModel):
    qualification: float
    workenv: float
    quality: float
    leadtime: float
    capacity: float
    economic: float
    independance: float
    capital: float
    task_id: int


class Project_id(BaseModel):
    project_id: int

class newSubTask(BaseModel):
    subtaskname: str 
    task_id: int
    subtask_finished: int