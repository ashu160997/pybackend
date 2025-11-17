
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
from ..app import oauth2


routers=APIRouter(prefix="/posts",tags=["posts"])

my_posts=[{"title":"food","content":"I love pizza","id":1},{"title":"car","content":"I love carz","id":2}]




@routers.get("/")
def get_data(db: Session = Depends(get_db)):
    #post=cursor.execute("""SELECT * FROM posts""")
    #post=post.fetchall()
    post=db.query(model.Post)
    return {"data":my_posts}

def get_d(idt):
    for i in my_posts:
        if i["id"] == idt:
            print("data for id:",i)
            return i

@routers.get("/{idt}",response_model=schemas.Post)
def get_data(idt:int,db: Session = Depends(get_db)):
    post=db.query(model.Post).filter(model.Post.id==idt)
    return {"post_detail":post}

@routers.post("/",status_code=status.HTTP_201_CREATED,response_model=List[schemas.Post])
def post_data(new_post:schemas.createPost,db:Session=Depends(get_db),get_curr_user:int=Depends(oauth2.get_current_user)):
    #new_post=model.Post(title=new_post.title,content=new_post.content,published=new_post.published)
    newpost=model.Post(**new_post.dict)
    db.add(newpost)
    db.commit()
    db.refresh(newpost)
    return {"data":new_post}

def find_index(idx):
    for i,p in enumerate(my_posts):
        if p["id"]==idx:
            return i
    return None

@routers.delete("/posts/{idt}")
def delete_posts(idt:int,db:Session=Depends(get_db)):
    #cursor.execute("""DELETE * FROM posts WHERE id=%s returning *""",(str(idt)))
    #del_post=cursor.fetchone()
    #conn.commit()
    #if del_post == None:
    #    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="{Not found in database}")
    post=db.query(model.Post).filter(model.Post.id==idt)
    post.delete()
    return {"deleted post":post}

@routers.put("/posts/{idt}")
def update_f(idt:int,post:schemas.PostCreate,db:Session=Depends(get_db)):
    #if x==None:
    #    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="{Not found in database}")
    post_dict=db.query(model.Post).filter(model.Post.id==idt)
    post_dict.update(post.dict())
    db.commit()
    return {"data":"updated the post"}