#!/usr/bin/env python3
from fastapi import APIRouter
from app.models import load_models
from pydantic import BaseModel

router = APIRouter(prefix="/translate", tags=["translation"])
model, tokenizer = load_models()["translate"]


class TranslationRequest(BaseModel):
    text: str
    target_lang: str = "fra_Latn"  # French as default


@router.post("/")
async def translate_text(request: TranslationRequest):
    inputs = tokenizer(request.text, return_tensors="pt").to(model.device)
    translated = model.generate(
        **inputs, forced_bos_token_id=tokenizer.lang_code_to_id[request.target_lang]
    )
    output = tokenizer.decode(translated[0], skip_special_tokens=True)

    return {
        "original": request.text,
        "translation": output,
        "language": request.target_lang,
    }
