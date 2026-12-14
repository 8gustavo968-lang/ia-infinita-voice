FROM python:3.11-slim

# Dependências de sistema necessárias para áudio e modelos
RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libsndfile1 \
    espeak-ng \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Instala as dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código
COPY . .

# Porta da API
EXPOSE 8000

# Variáveis padrão
ENV TTS_MODEL_NAME=tts_models/pt/cv/vits
ENV PYTHONUNBUFFERED=1

# Sobe a API
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
