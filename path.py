from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/sub")
def read_url():
    return {"Hello": "World internal page"}


users = {
    "1": {
        "name": "Nandu",
        "age": 30,
        "orders": [
            {"order_id": 1, "item": "Laptop", "price": 1000},
            {"order_id": 2, "item": "Mouse", "price": 50}
        ]
    },

    "2": {
        "name": "shiva",
        "age": 25,
        "orders": [
            {"order_id": 3, "item": "Keyboard", "price": 80},
            {"order_id": 4, "item": "Monitor", "price": 200}
        ]
    }
}


@app.get("/users/{user_id}")
def get_user(user_id: str):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    return users[user_id]from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/sub")
def read_url():
    return {"Hello": "World internal page"}


users = {
    "1": {
        "name": "Nandu",
        "age": 30,
        "orders": [
            {"order_id": 1, "item": "Laptop", "price": 1000},
            {"order_id": 2, "item": "Mouse", "price": 50}
        ]
    },

    "2": {
        "name": "shiva",
        "age": 25,
        "orders": [
            {"order_id": 3, "item": "Keyboard", "price": 80},
            {"order_id": 4, "item": "Monitor", "price": 200}
        ]
    }
}


@app.get("/users/{user_id}/order/{order_id}")
def get_user_order(user_id: str, order_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    return users[user_id]

@app.get("/users/{user_id}/orders/{order_id}")
def get_user_order(user_id: str, order_id: int):

    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    for order in users[user_id]["orders"]:
        if order["order_id"] == order_id:
            return order

    raise HTTPException(status_code=404, detail="Order not found")