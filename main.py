from fastapi import FastAPI
from routers import tone

app = FastAPI(
    title="Lane Transformers API",
    description="API for Tone Analysis, Translation and TTS",
    version="1.0",
)

# Include all routers
app.include_router(tone.router)
#app.include_router(translator.router)
#app.include_router(tts.router)


@app.get("/")
async def root():
    return {"message": "HF Transformers API"}
