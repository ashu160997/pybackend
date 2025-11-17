import psycopg2
from config import load_config

def connect():
    """ Connect to the PostgreSQL database server """
    try:
        # connecting to the PostgreSQL server
        with psycopg2.connect(user = "postgres",password = "postgres",host = "127.0.0.1",port = 5433,database = "fastapi") as conn:
            print('Connected to the PostgreSQL server.')
            return conn
    except (psycopg2.DatabaseError, Exception) as error:
        print(error)

conn=connect()
conn.autocommit=True
sql_insert='''insert into "users"(email,password) values('ashutosh125255@gmail.com','Prem99999');'''
sql_delete='''delete from "users";'''



if __name__ == '__main__':
    conn.cursor().execute(sql_insert)
