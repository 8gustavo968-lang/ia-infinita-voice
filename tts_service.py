"""
Wrapper simples e thread-safe em torno do Coqui TTS.
O modelo é carregado uma única vez (singleton) para reduzir latência.
"""
import os
import uuid
from pathlib import Path
from TTS.api import TTS

# Caminho / nome do modelo (pode ser sobrescrito por env)
MODEL_NAME = os.getenv("TTS_MODEL_NAME", "tts_models/pt/cv/vits")

# Diretório temporário para os WAVs gerados
OUTPUT_DIR = Path("/tmp/tts")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Carrega o modelo apenas uma vez na inicialização do processo
print(f"🔄 Carregando modelo TTS: {MODEL_NAME} ...")
_tts = TTS(model_name=MODEL_NAME, progress_bar=True, gpu=False)
print("✅ Modelo carregado e pronto!")


def synthesize(text: str, speaker_id: int | None = None) -> Path:
    """
    Gera um arquivo WAV a partir do texto.

    Args:
        text: Texto a ser sintetizado.
        speaker_id: Opcional. Alguns modelos multi-speaker aceitam índice.

    Returns:
        Path para o arquivo .wav gerado.
    """
    if not text or not text.strip():
        raise ValueError("Texto vazio")

    # Nome único para evitar colisão
    filename = f"{uuid.uuid4().hex}.wav"
    out_path = OUTPUT_DIR / filename

    # Gera o áudio
    # A maioria dos modelos single-speaker (como pt/cv/vits) não precisa de speaker
    kwargs = {"text": text, "file_path": str(out_path)}
    if speaker_id is not None:
        kwargs["speaker"] = speaker_id

    _tts.tts_to_file(**kwargs)

    return out_path
