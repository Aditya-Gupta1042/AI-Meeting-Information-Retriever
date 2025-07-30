import requests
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

UPLOAD_DIR=r"app\services\files"

os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    return JSONResponse({"file_path": file_path})

@router.post("/extract-audio")
def extract_audio(req: ExtractRequest):
    try:
        # print(req)
        audio_path = extract_audio_from_video(req.video_path)
        return {"status": "success", "message": "Audio extracted", "path": audio_path}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/transcribe")
def transcribe(req: ExtractRequest):
    try:
        # print(req)
        text = transcribe_audio_file(req.audio_path)
        return {"status": "success", "transcription": text}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/extract-info")
def extract_info(req: StoreRequest):
    try:
        # print(req)
        info = extract_information_from_transcript(req.transcript, req.audio_file)
        req.json_data = info
        
        url = "http://127.0.0.1:8000/store"
        response = requests.post(url, json={"audio_file": req.audio_file, "json_data": req.json_data})
        if response.status_code == 200 or response.status_code == 201:
            print("Success:", response.json())
        else:
            print(f"Failed with status code {response.status_code}: {response.text}")
        
        return {"status": "success", "info": info}
    except Exception as e:
        print("erroe in extract - ", e)
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/store")
def store(req: StoreRequest):
    try:
        # print("store ------------ ", req)
        # print("="*25)
        # for key, value in enumerate(req):
        #     print(f"{key} : {value}")
        meeting_id = str(uuid4())
        store_to_chroma(data=req.json_data, doc_id=meeting_id)
        insert_meeting(meeting_title=req.audio_file, meeting_id=meeting_id)
        return {"status": "success", "meeting_id": meeting_id}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/retrieve")
def retrieve(req: RetrieveRequest):
    try:
        ids = get_meeting_id(req.meeting_titles) if req.meeting_titles else None
        results = retrieve_from_chroma(ids)
        print(results)
        return {"status": "success", "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
