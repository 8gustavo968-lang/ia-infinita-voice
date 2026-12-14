#!/usr/bin/env bash
# Pré-baixa o modelo para acelerar o primeiro start do container
set -e

echo "Baixando modelo TTS português (VITS)..."

python - <<'PY'
from TTS.api import TTS
import os

model = os.getenv("TTS_MODEL_NAME", "tts_models/pt/cv/vits")
print(f"Modelo: {model}")
tts = TTS(model_name=model, progress_bar=True, gpu=False)
print("✅ Modelo baixado e cacheado com sucesso!")
PY
