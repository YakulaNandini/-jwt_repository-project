from fastapi import FastAPI
app = FastAPI()
users = [
    {"id": 1, "name": "Nandu", "age": 22},
    {"id": 2, "name": "Shiva", "age": 25}
]
@app.get("/users")
def read_users():
    return users

@app.post("/users")
def create_user(user: dict):
    users.append(user)
    return {"message": "User added successfully", "user": user}
 
@app.put("/users/{user_id}")
def update_user(user_id: int, user: dict):
    for u in users:
        if u["id"] == user_id:
            users.remove(u)
            users.append(user)
            return {"message": "User updated successfully", "user": user}
    return {"message": "User not found"}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for u in users:
        if u["id"] == user_id:
            users.remove(u)
            return {"message": "User deleted successfully"}
    return {"message": "User not found"}
