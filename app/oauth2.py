from jose import jwt,JWTERROR
from datetime import datetime,timedelta
import schemas
from fastapi import Depends,status,HTTPException
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="login")


#secret key
#algorithm
#expireTime

SECRET_KEY="jhgxsdfhjioqwsudyfuisoaidu12345623erfdt45y6ht"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRY_MIN=30

def create_access_token(data:dict):
    to_encode=data.copy()
    expire=datetime.utcnow()+timedelta(ACCESS_TOKEN_EXPIRY_MIN)
    to_encode.update({"exp":expire})
    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt

def verify_access_token(token:str,credentials_exception):
    try:
       payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
       id=payload.get("user_id")
       if not id:
        raise credentials_exception
       token_data=schemas.TokenData(id=id)
    except JWTERROR:
       raise credentials_exception
    
    return token_data



def get_current_user(token:str=Depends(oauth2_scheme)):
   credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="could not validate credential")
   return verify_access_token( token,credentials_exception)



