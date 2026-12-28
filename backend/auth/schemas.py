from pydantic import BaseModel, EmailStr, Field


class BaseUser(BaseModel):
    username:str=Field(min_length=3, max_length=50)
    password:str=Field(min_length=8, max_length=100)

class new_user(BaseUser):
    first_name:str=Field(min_length=1, max_length=50)
    last_name:str=Field(min_length=1, max_length=50)
    email:EmailStr