
from fastapi import FastAPI, File, UploadFile
import shutil
import os

app = FastAPI()

# Folder to store uploaded files
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.post("/upload")
def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    file.file.close()

    return {
        "message": "File uploaded successfully",
        "filename": file.filename,
        "content_type": file.content_type
    }
