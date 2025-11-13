
from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from fastapi.params import Body
from pydantic import BaseModel
from random import randrange
from typing import List
import psycopg
import time
from ..app import model ,schemas,util
from ..app.database import engine,session_local,get_db
from sqlalchemy.orm import Session

routers=APIRouter(prefix="/user",tags=["user"])


@routers.post("/")
def create_user(user:schemas.UserCreate,db:Session=Depends(get_db)):
    #hash the password - user.password
    
    user.password=util.hash(user.password)
    new_user=model.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@routers.get("/{id}",response_model=schemas.Userout)
def get_user(id:int,db:Session=Depends(get_db)):
    user=db.query(model.User).filter(model.id==id).first()

    return user