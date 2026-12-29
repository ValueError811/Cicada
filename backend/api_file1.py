#imports 
from fastapi import FastAPI
from backend.database import get_db
from fastapi import Depends
from backend.models import User
from pwdlib import PasswordHash
from backend.auth.schemas import BaseUser,new_user
from backend.auth.routes import router as auth_router
import uvicorn


app = FastAPI()
app.include_router(auth_router)

#the root endpoint
@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}

#testing the database connection
@app.get("/db-test")
async def db_test(db=Depends(get_db)):
    return {"message": "Database connection successful!"}




@app.post("/manual_login")
async def manual_login(user: BaseUser, db=Depends(get_db)):
    return {"message": "Manual login successful!"}



#testing here 
if __name__=="__main__":
    uvicorn.run("backend.api_file1:app", host="127.0.0.1",reload=True)

