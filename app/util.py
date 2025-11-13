from passlib.context import CryptContext


pwd_context=CryptContext(schems=["bcrypt"],deprecated="auto")

def hash(password:str):
    hashed_password=pwd_context.hash(password)
    return hashed_password

def verify(plainpass,hashpass):
    return pwd_context.verify(plainpass,hashpass)