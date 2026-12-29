from fastapi import APIRouter, Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.auth.schemas import new_user,BaseUser
from backend.auth.service import register_user, login_user
from backend.auth.security import create_token, get_current_user
from backend.models import User as DBUser

router=APIRouter(tags=["Authentcation"])

@router.post("/manual_signup")
def manual_signup(user:new_user,db:Session=Depends(get_db)):
    result=register_user(user,db)

    if result is  None:
        raise HTTPException(
            status_code=409,
            detail="the request could not be processed"
        )
    access_token=create_token(result.id)
    return {
        "message":"signup and login was sucessful",
        "access token": access_token,
        "token_type": "bearer"
    }

@router.post("/manual_login")
def manual_login(user:BaseUser,db:Session=Depends(get_db)):
    result=login_user(user,db)
    if result is None:
        raise HTTPException(
            status_code=401,
            detail="user_record not found"
        )
    access_token=create_token(result.id)
    return {
        "access token": access_token,
        "token_type": "bearer"
    }

@router.get("/profile")
def get_profile(current_user:DBUser=Depends(get_current_user)):
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email
    }
    

