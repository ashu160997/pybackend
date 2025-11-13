from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from fastapi.params import Body
from pydantic import BaseModel
from random import randrange
from typing import List
import psycopg
import time
from . import model
from .database import engine,session_local,get_db
from sqlalchemy.orm import Session
import schemas
import util
from ..routers import posts,user


model.Base.metadata.create_all(engine)

app = FastAPI()



@app.get('/sqlalchemy')
def test_posts(db: Session = Depends(get_db)):
    post=db.query(model.Post).all()
    print(post)
    return post

'''
try:
    conn=psycopg.connect(host='localhost',database='fastapi',user='postgres',password='Prem99999')
    cursor=conn.cursor()
    print("successfully connected to database")
except Exception as error:
    print('connection to database failed')
    print("error is ",error)
    time.sleep(2)'''


@app.include_router(posts.routers)
@app.include_router(user.routers)

@app.get("/")
def root():
    return {"message": "welcome to ashutoshapi"}

@routers.get("/posts")
def get_data(db: Session = Depends(get_db)):
    #post=cursor.execute("""SELECT * FROM posts""")
    #post=post.fetchall()
    post=db.query(model.Post)
    return {"data":my_posts}
