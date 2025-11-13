from .database import Base , Integer,string,Boolean,TIMESTAMP
from sqlalchemy import column,text


class Post(Base):
    __tablename__="posts"
    id=column(Integer,primary_key=True,nullable=False)
    title=column(string,nullable=False)
    content=column(string,nullable=False)
    published=column(Boolean,default=True)
    created_at =column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))

class User(Base):
    __tablename__="users"
    id=column(Integer,primary_key=True,nullable=False)
    email=column(string,nullable=False,unique=True)
    password=column(string,nullable=False)
    created_at =column(TIMESTAMP(timezone=True),nullable=False,server_default=text('now()'))








    