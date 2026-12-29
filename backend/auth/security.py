import os 
from dotenv import load_dotenv
from pwdlib import PasswordHash
import jwt
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends
from backend.database import get_db
from sqlalchemy.orm import Session
from backend.models import User as DBUser


load_dotenv()

password_hasher = PasswordHash.recommended()
def hash_password(password: str) -> str:
    return password_hasher.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hasher.verify(password, hashed_password)

secret_key=os.getenv("JWT_SECRET_KEY")
algorithm=os.getenv("JWT_ALGORITHM","HS256")
access_token_expire_minutes=os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","15")

if not secret_key:
    raise RuntimeError("secret key missing")


#function for making the jwt token 
def create_token(user_id:int):
    expire=datetime.now(timezone.utc)+timedelta(minutes=int(access_token_expire_minutes))
    payload={
        "sub":str(user_id),
        "exp":expire
    }
    token=jwt.encode(payload,secret_key,algorithm=algorithm)

    return token

def verify_token(token:str):
    try:
        payload=jwt.decode(token,secret_key,algorithms=[algorithm])

        return payload
    except jwt.InvalidTokenError:
        return None


bearer_scheme=HTTPBearer()

def get_current_user(
        credentials: HTTPAuthorizationCredentials= Depends(bearer_scheme),
        db:Session =Depends(get_db)
):
    token=credentials.credentials
    payload=verify_token(token)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="invalid or expired token",
        )
    user_id=payload.get("sub")

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="invalid token payload"
        )
    user=db.query(DBUser).filter(
          DBUser.id == int(user_id)
    ).first()

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="user not found"
        )
    return user
    

    