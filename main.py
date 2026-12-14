"""
API de Síntese de Voz Ultra-Realista
FastAPI + Coqui TTS
"""
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, JSONResponse
from pydantic import BaseModel, Field
from tts_service import synthesize

app = FastAPI(
    title="API de Voz Infinita",
    description="Text-to-Speech de alta qualidade com Coqui TTS (modelo português VITS)",
    version="1.0.0",
)


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000, description="Texto a ser falado")
    voice_id: int | None = Field(None, description="ID do falante (se o modelo for multi-speaker)")


@app.get("/")
async def root():
    return {
        "message": "API de Voz Ultra-Realista e Infinita 🎤",
        "docs": "/docs",
        "health": "/health",
        "synthesize": "POST /synthesize  {\"text\": \"...\"}",
    }


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/synthesize")
async def synth(req: TTSRequest):
    text = req.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Texto vazio")

    try:
        wav_path = synthesize(text, speaker_id=req.voice_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na síntese: {str(e)}")

    def iterfile():
        with open(wav_path, "rb") as f:
            while chunk := f.read(8192):
                yield chunk
        # Limpa o arquivo temporário depois de enviar
        try:
            Path(wav_path).unlink(missing_ok=True)
        except Exception:
            pass

    return StreamingResponse(
        iterfile(),
        media_type="audio/wav",
        headers={
            "Content-Disposition": 'inline; filename="speech.wav"',
            "Cache-Control": "no-cache",
        },
    )
