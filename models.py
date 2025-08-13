#!/usr/bin/env python3
import os
from transformers import pipeline, AutoModelForSequenceClassification, AutoTokenizer
import torch

MODEL_BASE_PATH = "/app/models"
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

def load_models():
    models = {}
    
    try:
        # Tone Analysis Model
        tone_model_path = os.path.join(MODEL_BASE_PATH, "multilingual-sentiment-analysis")
        tone_model = pipeline(
            "text-classification",
            model=tone_model_path,
            device=DEVICE
        )
        models["tone"] = tone_model
        
        """
        # Translation Model
        translation_path = os.path.join(MODEL_BASE_PATH, "nllb-200-distilled-600M")
        translation_model = AutoModelForSeq2SeqLM.from_pretrained(
            translation_path,
            device_map="auto"
        )
        translation_tokenizer = AutoTokenizer.from_pretrained(translation_path)
        models["translate"] = (translation_model, translation_tokenizer)
        
        # TTS Model
        tts_path = os.path.join(MODEL_BASE_PATH, "bark-small")
        tts_model = pipeline(
            "text-to-speech",
            model=tts_path,
            device=DEVICE
        )
        models["tts"] = tts_model
        """
        
    except Exception as e:
        raise RuntimeError(f"Failed to load models: {str(e)}")

    return models