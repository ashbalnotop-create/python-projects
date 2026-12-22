
import os
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, BackgroundTasks, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from converter import DocumentConverter

app = FastAPI(title="Universal PDF Converter")

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

converter = DocumentConverter(upload_dir=UPLOAD_DIR)

# Serve static files for frontend
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def read_index():
    return FileResponse("static/index.html")

def cleanup_dir(dir_path: str):
    if os.path.exists(dir_path):
        shutil.rmtree(dir_path)

@app.post("/api/convert")
async def convert_document(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    # Validate file size (100MB max)
    MAX_FILE_SIZE = 100 * 1024 * 1024
    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large. Maximum size is 100MB.")

    task_id = str(uuid.uuid4())
    task_dir = os.path.join(UPLOAD_DIR, task_id)
    os.makedirs(task_dir, exist_ok=True)

    input_path = os.path.join(task_dir, file.filename)
    with open(input_path, "wb") as f:
        f.write(content)

    try:
        output_pdf = converter.convert_to_pdf(input_path, task_dir)
        # Schedule cleanup after 30 minutes
        background_tasks.add_task(cleanup_dir, task_dir)

        return {
            "success": True,
            "filename": os.path.basename(output_pdf),
            "download_url": f"/api/download/{task_id}/{os.path.basename(output_pdf)}"
        }
    except Exception as e:
        cleanup_dir(task_dir)
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/api/download/{task_id}/{filename}")
async def download_file(task_id: str, filename: str):
    file_path = os.path.join(UPLOAD_DIR, task_id, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path, media_type="application/pdf", filename=filename)
