#!/usr/bin/env python3
from fastapi import APIRouter
from models import load_models
from pydantic import BaseModel

router = APIRouter(prefix="/tones", tags=["tone analysis"])
models = load_models()


class TextInput(BaseModel):
    text: str


@router.post("/analyze")
async def analyze_tone(input: TextInput):
    result = models["tone"](input.text)
    return {"text": input.text, "analysis": result}
