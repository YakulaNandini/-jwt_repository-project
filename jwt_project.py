
from fastapi import FastAPI, HTTPException
import jwt
from datetime import datetime, timedelta, timezone

app = FastAPI()

SECRET_KEY = "mysecret123"
ALGORITHM = "HS256"

users = {
    "nandu": "12345"
}

# Login API
@app.post("/login")
def login(username: str, password: str):

    if username not in users or users[username] != password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    payload = {
        "sub": username,
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer"
    }


# Verify JWT token
@app.get("/profile")
def profile(token: str):

    try:
        data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return {
            "message": "Token valid",
            "username": data["sub"]
        }

    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
