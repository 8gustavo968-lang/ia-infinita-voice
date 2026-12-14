# API de Voz Ultra-Realista e "Infinita"

API REST gratuita de Text-to-Speech de alta qualidade usando **Coqui TTS** (modelo VITS português) + **FastAPI** + **Docker**.

Pronto para deploy em **Railway** ou **Fly.io** (plano free).

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/synthesize` | Recebe `{"text": "..."}` e retorna áudio WAV |
| `GET`  | `/health`     | Health-check |
| `GET`  | `/`           | Info da API |

## Exemplo de uso

```bash
curl -X POST https://sua-url.up.railway.app/synthesize \
  -H "Content-Type: application/json" \
  -d '{"text": "Olá! Esta é uma voz gerada com Coqui TTS."}' \
  --output fala.wav
```

## Estrutura

```
├── main.py              # FastAPI app
├── tts_service.py       # Wrapper do Coqui TTS
├── requirements.txt
├── Dockerfile
├── download_model.sh    # Pré-baixa o modelo (opcional)
└── README.md
```

## Rodando localmente

```bash
# 1. Build
docker build -t voice-api .

# 2. Run
docker run -p 8000:8000 voice-api

# 3. Teste
curl -X POST http://localhost:8000/synthesize \
  -H "Content-Type: application/json" \
  -d '{"text": "Olá, bem-vindo à API de voz infinita."}' \
  --output out.wav
```

## Deploy no Railway (recomendado)

1. Crie conta em [railway.app](https://railway.app) e conecte o GitHub
2. **New Project** → Deploy from GitHub repo → selecione este repositório
3. Railway detecta o `Dockerfile` automaticamente
4. Defina a porta **8000** (Settings → Networking)
5. Deploy! A URL pública ficará disponível em poucos minutos

> **Nota:** Na primeira execução o modelo (~150-300 MB) será baixado. Isso pode levar 1-3 minutos.

## Deploy no Fly.io

```bash
fly launch --name voice-api --region gru --no-deploy
fly secrets set TTS_MODEL_NAME=tts_models/pt/cv/vits
fly deploy
```

## Modelo usado

- **Modelo padrão:** `tts_models/pt/cv/vits` (VITS treinado em Common Voice português)
- Qualidade boa em CPU, baixo consumo de memória
- Licença permissiva (BSD)

Você pode trocar o modelo via variável de ambiente `TTS_MODEL_NAME`.

Para qualidade ainda maior (com clonagem de voz) use XTTS-v2, mas ele é bem mais pesado (~1.8 GB) e tem licença não-comercial.

## Licença

MIT (código). O modelo VITS pt/cv segue a licença do dataset Common Voice / Coqui.
