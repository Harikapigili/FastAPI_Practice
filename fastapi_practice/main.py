from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class User(BaseModel):
    name: str
    age: int
    
@app.post("/add-user")
def add_user(user: User):
    return {"message":"User added successfully", "user": user}