"""
Wrapper em torno do Coqui TTS com suporte a:
- Modelo leve padrão (VITS pt)
- Modelo XTTS-v2 para multi-idioma + clonagem de voz
"""
import os
import uuid
from pathlib import Path
from TTS.api import TTS

# Modelo padrão (leve, bom para free tier)
DEFAULT_MODEL = os.getenv("TTS_MODEL_NAME", "tts_models/pt/cv/vits")

# Se quiser forçar XTTS (mais pesado, mas permite clonar voz):
# TTS_MODEL_NAME=tts_models/multilingual/multi-dataset/xtts_v2

OUTPUT_DIR = Path("/tmp/tts")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print(f"🔄 Carregando modelo TTS: {DEFAULT_MODEL} ...")
_tts = TTS(model_name=DEFAULT_MODEL, progress_bar=True, gpu=False)
print("✅ Modelo carregado e pronto!")

# Detecta se é modelo com suporte a clonagem / multi-speaker
IS_XTTS = "xtts" in DEFAULT_MODEL.lower()


def synthesize(
    text: str,
    speaker_id: str | int | None = None,
    language: str = "pt",
    speaker_wav: str | None = None,
) -> Path:
    """
    Gera um arquivo WAV a partir do texto.

    Args:
        text: Texto a ser sintetizado.
        speaker_id: Nome ou índice do falante (XTTS tem vários built-in).
        language: Código do idioma (pt, en, es, etc). Só usado no XTTS.
        speaker_wav: Caminho para um áudio de referência (6+ segundos) para clonar a voz.

    Returns:
        Path para o arquivo .wav gerado.
    """
    if not text or not text.strip():
        raise ValueError("Texto vazio")

    filename = f"{uuid.uuid4().hex}.wav"
    out_path = OUTPUT_DIR / filename

    kwargs = {
        "text": text,
        "file_path": str(out_path),
    }

    if IS_XTTS:
        # XTTS exige language e aceita speaker ou speaker_wav
        kwargs["language"] = language
        if speaker_wav:
            kwargs["speaker_wav"] = speaker_wav
        elif speaker_id:
            kwargs["speaker"] = speaker_id
        else:
            # speaker padrão do XTTS
            kwargs["speaker"] = "Claribel Dervla"  # voz feminina padrão
    else:
        # Modelo simples (VITS pt/cv)
        if speaker_id is not None:
            kwargs["speaker"] = speaker_id

    _tts.tts_to_file(**kwargs)
    return out_path


def list_speakers() -> list[str]:
    """Retorna lista de falantes disponíveis (quando o modelo suporta)."""
    try:
        if hasattr(_tts, "speakers") and _tts.speakers:
            return list(_tts.speakers)
    except Exception:
        pass
    return []
