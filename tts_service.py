"""
TTS Service - Uma única voz realista e expressiva
Usa XTTS-v2 com uma voz feminina de alta qualidade.
"""
import os
import uuid
from pathlib import Path
from TTS.api import TTS

# Modelo de alta qualidade com boa expressividade
MODEL_NAME = os.getenv("TTS_MODEL_NAME", "tts_models/multilingual/multi-dataset/xtts_v2")

# Voz fixa (feminina, natural e expressiva)
DEFAULT_SPEAKER = os.getenv("TTS_SPEAKER", "Claribel Dervla")

OUTPUT_DIR = Path("/tmp/tts")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print(f"🔄 Carregando modelo: {MODEL_NAME}")
print(f"🎙️  Voz fixa: {DEFAULT_SPEAKER}")

_tts = TTS(model_name=MODEL_NAME, progress_bar=True, gpu=False)

print("✅ Modelo carregado e pronto!")


def synthesize(text: str, language: str = "pt") -> Path:
    """
    Gera áudio com a voz realista e expressiva configurada.
    """
    if not text or not text.strip():
        raise ValueError("Texto vazio")

    out_path = OUTPUT_DIR / f"{uuid.uuid4().hex}.wav"

    _tts.tts_to_file(
        text=text.strip(),
        file_path=str(out_path),
        speaker=DEFAULT_SPEAKER,
        language=language,
    )

    return out_path
