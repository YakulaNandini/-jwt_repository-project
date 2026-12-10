from fastapi import FastAPI
from pydantic import BaseModel
get_details = {}
count_id = 1
app = FastAPI()
class User(BaseModel):
    name:str
    phone:int
    email:str
@app.post("/create")
def create_user(user:User):
    global count_id
    get_details[count_id] = user
    count_id += 1
    return user
@app.get("/users")
def get_user(user_id:int):
    return get_details

    