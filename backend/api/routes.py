from fastapi import APIRouter, UploadFile, File
import os
import shutil

from services.document_loader import load_document_text
from services.vector_store import add_text_to_vector_store
from services.rag_service import answer_question
from services.youtube_loader import load_youtube_transcript

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = load_document_text(file_path)

    metadata = {
        "source": "document",
        "filename": file.filename
    }

    add_text_to_vector_store(text, metadata)

    return {
        "status": "success",
        "active_context": "document",
        "filename": file.filename,
        "message": "Previous context cleared. Document is now active."
    }


@router.post("/youtube")
async def upload_youtube_video(payload: dict):
    url = payload.get("url")

    if not url:
        return {"status": "error", "message": "YouTube URL required"}

    try:
        text, metadata = load_youtube_transcript(url)
        add_text_to_vector_store(text, metadata)

        return {
            "status": "success",
            "active_context": "youtube",
            "title": metadata["title"],
            "channel": metadata["channel"],
            "message": "Previous context cleared. YouTube video is now active."
        }

    except Exception:
        return {
            "status": "unavailable",
            "message": "Could not retrieve transcript for this video"
        }


@router.post("/ask")
async def ask_question(payload: dict):
    question = payload.get("question")

    if not question:
        return {"status": "error", "message": "Question is required"}

    result = answer_question(question)

    return {
        "status": "success",
        "answer": result["answer"],
        "source": result["source"]
    }
