from fastapi import APIRouter, Depends, HTTPException
from starlette import status
from passlib.context import CryptContext
from database import get_db
from typing import Annotated
from sqlalchemy.orm import Session

from models import Users
from .auth import get_current_user
from pydantic import BaseModel, Field, ConfigDict

router = APIRouter(
    prefix = "/user",
    tags = ["user"]
)



class UserResponse(BaseModel):
    id: int
    email: str
    username: str
    first_name: str
    last_name: str
    role: str
    is_active: bool

    model_config = ConfigDict(from_attributes=True)


class UserVerification(BaseModel):
    password: str
    new_password: str = Field(min_length=6)

db_dependency = Annotated[Session,Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]
bcrypt_context = CryptContext(schemes=['bcrypt'], deprecated = 'auto')

@router.get("/", status_code=status.HTTP_200_OK, response_model=UserResponse)
def get_user(db: db_dependency, user: user_dependency):
    user = db.query(Users).filter(Users.id == user.get("id")).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication Failed")
    return user

@router.put("/password", status_code=status.HTTP_204_NO_CONTENT)
def update_user_password(user: user_dependency, db: db_dependency,
                               user_verification: UserVerification):
    user_model = db.query(Users).filter(Users.id == user.get("id")).first()
    if not user_model:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication Failed")
    if not bcrypt_context.verify(user_verification.password, user_model.hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect Password")
    user_model.hashed_password = bcrypt_context.hash(user_verification.new_password)

    db.commit()
