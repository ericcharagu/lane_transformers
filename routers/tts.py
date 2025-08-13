#!/usr/bin/env python3
from fastapi import APIRouter, Response
from fastapi.responses import FileResponse
from models import load_models
from pydantic import BaseModel
import tempfile
import os

router = APIRouter(prefix="/tts", tags=["text-to-speech"])
tts = load_models()["tts"]


class TTSRequest(BaseModel):
    text: str
    voice_preset: str = "v2/en_speaker_6"  # Default female voice


@router.post("/generate")
async def generate_speech(request: TTSRequest):
    output = tts(request.text, voice_preset=request.voice_preset)

    # Save to temp file
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as fp:
        output["audio"].export(fp.name, format="wav")
        return FileResponse(fp.name, media_type="audio/wav", filename="speech.wav")
