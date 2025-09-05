from fastapi import FastAPI
from app.api.routes import router

import utils.transport
import utils.session
app = FastAPI(
    title="Audio Transcription Microservice",
    description="Convierte audio en texto usando OpenAI Whisper",
    version="1.0.0"
)

app.include_router(router, prefix="/api")
