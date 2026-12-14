"""
API de Voz Realista e Expressiva
Uma única voz de alta qualidade.
"""
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from pydantic import BaseModel, Field
from tts_service import synthesize

app = FastAPI(
    title="API de Voz Realista",
    description="Uma voz realista e expressiva com Coqui XTTS",
    version="2.0.0",
)


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=2000, description="Texto a ser falado")
    language: str = Field("pt", description="Idioma (pt, en, es...)")


@app.get("/")
async def root():
    return {
        "message": "API de Voz Realista e Expressiva 🎙️",
        "voz": "Claribel Dervla (XTTS)",
        "demo": "/demo",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.get("/demo")
async def demo():
    return FileResponse("demo.html")


@app.post("/synthesize")
async def synth(req: TTSRequest):
    text = req.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Texto vazio")

    try:
        wav_path = synthesize(text=text, language=req.language)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    def iterfile():
        with open(wav_path, "rb") as f:
            while chunk := f.read(8192):
                yield chunk
        try:
            Path(wav_path).unlink(missing_ok=True)
        except Exception:
            pass

    return StreamingResponse(
        iterfile(),
        media_type="audio/wav",
        headers={"Content-Disposition": 'inline; filename="speech.wav"'},
    )
