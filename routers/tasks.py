
from pydantic import BaseModel, Field, ConfigDict
from starlette import status
from typing import Annotated
from database import get_db
from fastapi import Depends, Path, APIRouter, HTTPException
from sqlalchemy.orm import Session
from models import Task
from routers.auth import get_current_user
from sqlalchemy.exc import SQLAlchemyError

router = APIRouter(
    prefix = "/tasks",
    tags = ["tasks"]
)

db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

class TaskRequest(BaseModel):
    description:str = Field(min_length=3, max_length=100)
    title:str = Field(min_length=3, max_length=100)
    priority:int = Field(gt=0, lt=6)
    complete:bool = False

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: int
    complete: bool

    model_config = ConfigDict(from_attributes=True)

@router.post("/", status_code= status.HTTP_201_CREATED, response_model=TaskResponse)
def create_task(user: user_dependency,db:db_dependency,
                      task_request: TaskRequest):

    try:
        new_task = Task(**task_request.model_dump(), owner_id=user.get("id"))
        db.add(new_task)
        db.commit()
        db.refresh(new_task)

        return new_task

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Something went wrong while creating the task.")

@router.get("/", status_code=status.HTTP_200_OK, response_model=list[TaskResponse])
def read_all(user: user_dependency, db:db_dependency):

    return db.query(Task).order_by(Task.id.asc()).filter(Task.owner_id == user.get("id")).all()

@router.get("/{task_id}", status_code=status.HTTP_200_OK, response_model=TaskResponse)
def read_task_by_id(user: user_dependency, db:db_dependency,task_id:int = Path(gt=0)):

    task_model = db.query(Task).filter(Task.id == task_id) \
                  .filter(Task.owner_id == user.get("id")).first()
    if task_model is None:
        raise HTTPException(status_code=404, detail="Task not found.")
    return task_model

@router.put("/{task_id}", status_code= status.HTTP_200_OK, response_model= TaskResponse)
def update_task(user: user_dependency, db:db_dependency, task_request: TaskRequest,
                      task_id: int = Path(gt=0)):

    task_model = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.get("id"))\
                  .first()
    if task_model is None:
        raise HTTPException(status_code=404, detail="Task not found.")
    task_model.title = task_request.title
    task_model.description = task_request.description
    task_model.priority = task_request.priority
    task_model.complete = task_request.complete

    db.commit()
    db.refresh(task_model)
    return task_model

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task_by_id(user: user_dependency,
                            db:db_dependency, task_id:int = Path(gt=0)):

    task_model = db.query(Task).filter(Task.id == task_id, Task.owner_id == user.get("id"))\
                  .first()
    if task_model is None:
        raise HTTPException(status_code=404, detail="Task not found.")
    db.delete(task_model)
    db.commit()
