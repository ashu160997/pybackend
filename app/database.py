from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlmodel import Field, Session, SQLModel, create_engine, select
from sqlalchemy.ext.declarative import declarative_base

SQL_ALCHMEY_DATABASE ='postgresql://postgres:Prem@99999@localhost/fastapi'

engine=create_engine(SQL_ALCHMEY_DATABASE)

session_local=Session.sessionmaker(autocommit='false',autoflush=False,bind=engine)

base=declarative_base()


def get_db():
    db=session_local()
    try:
        yield db
    finally:
        db.close()