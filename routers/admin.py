from starlette import status
from typing import Annotated
from database import get_db
from fastapi import Depends, Path, APIRouter, HTTPException
from sqlalchemy.orm import Session
from models import Task
from routers.auth import get_current_user
from routers.tasks import TaskResponse

router = APIRouter(
    prefix= "/admin",
    tags=["admin"]
)



db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]

def admin_dependency(user: user_dependency):
    if user is None or user.get("user_role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required."
        )
    return user

@router.get("/tasks", status_code=status.HTTP_200_OK, response_model=list[TaskResponse])
def read_all_tasks(user: Annotated[dict, Depends(admin_dependency)], db: db_dependency):

    return db.query(Task).order_by(Task.id.asc()).all()

@router.delete("/task/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task_by_id(user: Annotated[dict, Depends(admin_dependency)], db: db_dependency,
                            task_id: int = Path(gt=0)):

    task_model = db.query(Task).filter(Task.id == task_id).first()
    if task_model is None:
        raise HTTPException(status_code=404, detail="Task not found.")

    db.delete(task_model)
    db.commit()
