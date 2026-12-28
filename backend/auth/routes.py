from fastapi import APIRouter, Depends
from fastapi import HTTPException
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.auth.schemas import new_user,BaseUser
from backend.auth.service import register_user, login_user
router=APIRouter(tags=["Authentcation"])

@router.post("/manual_signup")
def manual_signup(user:new_user,db:Session=Depends(get_db)):
    result=register_user(user,db)

    if result is  None:
        raise HTTPException(
            status_code=409,
            detail="the request could not be processed"
        )
    return {
        "message": "manual signup was sucessfully done",
        "user": result.id
    }

@router.post("/manual_login")
def manual_login(user:BaseUser,db:Session=Depends(get_db)):
    result=login_user(user,db)
    if result is None:
        raise HTTPException(
            status_code=401,
            detail="user_record not found"
        )
    return "user record found sucessfully"
    

