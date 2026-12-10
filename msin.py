from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get('/sub')
def read_url():
    return {"Hello": "World internal page"}