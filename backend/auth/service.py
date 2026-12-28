from sqlalchemy.orm import Session
from backend.models import User as DBUser
from backend.auth.schemas import new_user,BaseUser
from backend.auth.security import hash_password, verify_password


#registration of new users manually 
def register_user(user:new_user,db:session):
    existing_username=db.query(DBUser).filter(DBUser.username==user.username).first()

    if existing_username:
        return None
    existing_email=db.query(DBUser).filter(DBUser.email==user.email).first()

    if existing_email:
        return None
    
    hashed_password=hash_password(user.password)

    new_user_data=DBUser(
        first_name=user.first_name,
        last_name=user.last_name,
        username=user.username,
        email=user.email,
        password_hash=hashed_password
    )

    db.add(new_user_data)
    db.commit()
    db.refresh(new_user_data)

    return new_user_data


#manual login of users 
def login_user(user: BaseUser, db: Session):

    user_found = db.query(DBUser).filter(
        DBUser.username == user.username
    ).first()

    if not user_found:
        return None

    if verify_password(user.password, user_found.password_hash):
        return user_found

    return None

