from fastapi import FastAPI,Response,status,HTTPException,Depends,APIRouter
from fastapi.params import Body
#from pydantic import BaseModel
#from random import randrange
#from typing import List
import psycopg
import time
#from . import model
#from .database import engine,session_local,get_db
from configparser import ConfigParser
import psycopg2


#model.Base.metadata.create_all(engine)

app = FastAPI()

def load_config(filename='database.ini', section='postgresql'):
    parser = ConfigParser()
    parser.read(filename)

    # get section, default to postgresql
    config = {}
    if parser.has_section(section):
        params = parser.items(section)
        for param in params:
            config[param[0]] = param[1]
    else:
        raise Exception('Section {0} not found in the {1} file'.format(section, filename))

    return config

def connect(config):
    """ Connect to the PostgreSQL database server """
    try:
        # connecting to the PostgreSQL server
        with psycopg2.connect(dbname="fastapi",user="postgres",password="Prem99999",host="127.0.0.1",port="5433") as conn:
            print('Connected to the PostgreSQL server.')
            return conn
    except (psycopg2.DatabaseError, Exception) as error:
        print(error)

config=load_config()
conn=connect(config)

conn.cursor().execute("""CREATE TABLE "Users"(
                email varchar(80) PRIMARY KEY,
                password varchar(80) NOT NULL
                )""")

res=conn.cursor().execute("""select * from user;""")
res1=conn.cursor().execute("""insert into users(email,password) values('ashutoshsrp','jhgfghjk');""")

print(res)
    

#@app.get('/sqlalchemy')
#def test_posts(db: Session = Depends(get_db)):
#    post=db.query(model.Post).all()
#    print(post)
#    return post




#@app.include_router(posts.routers)
#@app.include_router(user.routers)

@app.get("/")
def root():
    return {"message": "welcome to ashutoshapi"}

