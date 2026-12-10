from fastapi import FastAPI

app = FastAPI()

users = [
    {"id": 1, "name": "Nandu", "age": 22},
    {"id": 2, "name": "Shiva", "age": 25}
]


# CREATE
@app.post("/users")
def create_user(user: dict):
    users.append(user)
    return {
        "message": "User created successfully",
        "user": user
    }


# READ ALL
@app.get("/users")
def get_users():
    return users


# READ ONE
@app.get("/users/{user_id}")
def get_user(user_id: int):

    for user in users:
        if user["id"] == user_id:
            return user

    return {"message": "User not found"}


# UPDATE
@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: dict):

    for user in users:
        if user["id"] == user_id:
            user["name"] = updated_user["name"]
            user["age"] = updated_user["age"]

            return {
                "message": "User updated successfully",
                "user": user
            }

    return {"message": "User not found"}


# DELETE
@app.delete("/users/{user_id}")
def delete_user(user_id: int):

    for user in users:
        if user["id"] == user_id:
            users.remove(user)

            return {
                "message": "User deleted successfully"
            }

    return {"message": "User not found"}