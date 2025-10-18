import requests
import logging
from fastapi import APIRouter, HTTPException, File, UploadFile

from uuid import uuid4

import os
import shutil

from app.services.audio_video import extract_audio_from_video
from app.services.transcription import transcribe_audio_file
from app.services.llm_processing import extract_information_from_transcript
from app.services.chroma_service import store_to_chroma, retrieve_from_chroma
from app.models.schemas import ExtractRequest, StoreRequest, RetrieveRequest
from app.database.db_ops import insert_meeting, get_meeting_id
from fastapi.responses import JSONResponse


router = APIRouter()
logger = logging.getLogger(__name__)

UPLOAD_DIR = r"app\services\files"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # create a directory for this uploaded file using its base name (without extension)
    base_name = os.path.splitext(file.filename)[0]
    target_dir = os.path.join(UPLOAD_DIR, base_name)
    os.makedirs(target_dir, exist_ok=True)
    file_path = os.path.join(target_dir, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    logger.info(f"Uploaded file saved to {file_path}")
    return JSONResponse({"file_path": file_path, "folder": target_dir})

@router.post("/extract-audio")
def extract_audio(req: ExtractRequest):
    try:
        logger.debug(f"extract_audio request: {req}")
        if not req.video_path or not os.path.exists(req.video_path):
            logger.error(f"Video file not found: {req.video_path}")
            raise HTTPException(status_code=400, detail=f"Video file not found: {req.video_path}")
        audio_path = extract_audio_from_video(req.video_path)
        return {"status": "success", "message": "Audio extracted", "path": audio_path}
    except RuntimeError as e:
        if "No audio stream found in video" in str(e):
            logger.error(str(e))
            raise HTTPException(status_code=400, detail=str(e))
        logger.exception("Failed to extract audio")
        raise HTTPException(status_code=500, detail=str(e))
    except Exception as e:
        logger.exception("Failed to extract audio")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/transcribe")
def transcribe(req: ExtractRequest):
    try:
        logger.debug(f"transcribe request: {req}")
        if not req.audio_path or not os.path.exists(req.audio_path):
            logger.error(f"Audio file not found: {req.audio_path}")
            raise HTTPException(status_code=400, detail=f"Audio file not found: {req.audio_path}")
        text = transcribe_audio_file(req.audio_path)
        return {"status": "success", "transcription": text}
    except HTTPException:
        # re-raise HTTP exceptions created above
        raise
    except Exception as e:
        logger.exception("Failed to transcribe audio")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/extract-info")
def extract_info(req: StoreRequest):
    try:
        logger.debug(f"extract_info request: {req}")
        info = extract_information_from_transcript(req.transcript, req.audio_file)
        req.json_data = info
        
        url = "http://127.0.0.1:8000/store"
        response = requests.post(url, json={"audio_file": req.audio_file, "json_data": req.json_data})
        if response.status_code == 200 or response.status_code == 201:
            logger.info(f"Store success: {response.json()}")
        else:
            logger.warning(f"Store failed with status code {response.status_code}: {response.text}")

        return {"status": "success", "info": info}
    except Exception as e:
        logger.exception(f"error in extract - {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/store")
def store(req: StoreRequest):
    try:
        meeting_id = str(uuid4())
        store_to_chroma(data=req.json_data, doc_id=meeting_id)
        insert_meeting(meeting_title=req.audio_file, meeting_id=meeting_id)
        logger.info(f"Stored meeting {req.audio_file} with id {meeting_id}")
        return {"status": "success", "meeting_id": meeting_id}
    except Exception as e:
        logger.exception("Failed to store meeting")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/retrieve")
def retrieve(req: RetrieveRequest):
    try:
        ids = get_meeting_id(req.meeting_titles) if req.meeting_titles else None
        results = retrieve_from_chroma(ids)
        logger.debug(f"retrieve results: {results}")
        if not results or 'results' not in results:
            return {"status": "success", "results": []}
        return {"status": "success", "results": results['results']}
    except Exception as e:
        logger.exception("Failed to retrieve results")
        raise HTTPException(status_code=500, detail=str(e))
