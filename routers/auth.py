from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from fastapi.params import Body
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from pydantic import BaseModel
from random import randrange
from typing import List
import psycopg
import time
from ..app import model ,schemas,util
from ..app.database import engine,session_local,get_db
from ..app import oauth2
from sqlalchemy.orm import Session

routers=APIRouter(tags=["Authentication"])

@routers.post("/login")
def login(user_cred:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    user = db.query(model.User).filter(model.User.email==user_cred.username).first()
    if not util.verify(user_cred.password,user.password):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="invalid credential")
    
    user_token=oauth2.create_access_token(data={"user_id":user.id})

    return {"token":user_token}
