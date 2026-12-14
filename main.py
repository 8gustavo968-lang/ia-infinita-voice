"""
API de Síntese de Voz Ultra-Realista
FastAPI + Coqui TTS
Suporta troca de voz e clonagem (quando usando XTTS)
"""
from pathlib import Path
from fastapi import FastAPI, HTTPException, File, UploadFile, Form
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from tts_service import synthesize, list_speakers, IS_XTTS
import shutil
import uuid

app = FastAPI(
    title="API de Voz Infinita",
    description="Text-to-Speech de alta qualidade com Coqui TTS. Suporta troca de voz e clonagem.",
    version="1.1.0",
)

# Serve o demo.html na raiz /demo
@app.get("/demo")
async def demo_page():
    return FileResponse("demo.html")


class TTSRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=1500, description="Texto a ser falado")
    voice_id: str | int | None = Field(None, description="Nome ou ID do falante")
    language: str = Field("pt", description="Idioma (pt, en, es, fr, ...). Usado no XTTS")


@app.get("/")
async def root():
    return {
        "message": "API de Voz Ultra-Realista e Infinita 🎤",
        "version": "1.1.0",
        "modelo_xtts": IS_XTTS,
        "docs": "/docs",
        "demo": "/demo",
        "health": "/health",
        "synthesize": "POST /synthesize",
        "speakers": "GET /speakers",
    }


@app.get("/health")
async def health():
    return {"status": "ok", "xtts": IS_XTTS}


@app.get("/speakers")
async def speakers():
    """Lista os falantes disponíveis no modelo atual."""
    return {"speakers": list_speakers(), "xtts": IS_XTTS}


@app.post("/synthesize")
async def synth(req: TTSRequest):
    text = req.text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Texto vazio")

    try:
        wav_path = synthesize(
            text=text,
            speaker_id=req.voice_id,
            language=req.language,
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na síntese: {str(e)}")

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
        headers={
            "Content-Disposition": 'inline; filename="speech.wav"',
            "Cache-Control": "no-cache",
        },
    )


@app.post("/synthesize-clone")
async def synth_clone(
    text: str = Form(...),
    language: str = Form("pt"),
    reference_audio: UploadFile = File(...),
):
    """
    Clona a voz a partir de um áudio de referência (recomendado 6–15 segundos limpos).
    Só funciona bem com o modelo XTTS.
    """
    if not IS_XTTS:
        raise HTTPException(
            status_code=400,
            detail="Clonagem só disponível com o modelo XTTS. Defina TTS_MODEL_NAME=tts_models/multilingual/multi-dataset/xtts_v2",
        )

    text = text.strip()
    if not text:
        raise HTTPException(status_code=400, detail="Texto vazio")

    # Salva o áudio de referência temporariamente
    ref_path = Path("/tmp/tts") / f"ref_{uuid.uuid4().hex}.wav"
    try:
        with open(ref_path, "wb") as f:
            shutil.copyfileobj(reference_audio.file, f)

        wav_path = synthesize(
            text=text,
            language=language,
            speaker_wav=str(ref_path),
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na clonagem: {str(e)}")
    finally:
        ref_path.unlink(missing_ok=True)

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
        headers={"Content-Disposition": 'inline; filename="cloned.wav"'},
    )
