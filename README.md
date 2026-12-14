# API de Voz Ultra-Realista e "Infinita"

API REST de Text-to-Speech com **Coqui TTS** + **FastAPI** + **Docker**.

Agora com suporte a **troca de voz** e **clonagem de voz** ("mudar a voz dela").

## O que dá pra fazer

- Gerar fala em português (e outros idiomas)
- Escolher entre várias vozes femininas/masculinas (com XTTS)
- **Clonar qualquer voz** enviando um áudio de referência de 6–15 segundos

## Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| `POST` | `/synthesize` | Texto → áudio WAV (com opção de voz e idioma) |
| `POST` | `/synthesize-clone` | Clona a voz a partir de um áudio de referência |
| `GET`  | `/speakers` | Lista os falantes disponíveis |
| `GET`  | `/demo` | Página de demonstração interativa |
| `GET`  | `/health` | Health-check |

## Exemplo rápido

```bash
# Voz padrão
curl -X POST http://localhost:8000/synthesize \
  -H "Content-Type: application/json" \
  -d '{"text": "Olá! Mudando a voz dela agora.", "language": "pt"}' \
  --output fala.wav

# Escolhendo uma voz feminina específica (precisa do modelo XTTS)
curl -X POST http://localhost:8000/synthesize \
  -H "Content-Type: application/json" \
  -d '{"text": "Oi, eu sou a Claribel.", "language": "pt", "voice_id": "Claribel Dervla"}' \
  --output claribel.wav
```

## Como mudar a voz dela

### Opção 1 – Selecionar uma voz pronta (XTTS)
No demo (`/demo`) ou na API, escolha uma das vozes femininas:
- Claribel Dervla
- Daisy Studious
- Ana Florence
- Sofia Hellen
- etc.

### Opção 2 – Clonar a voz dela de verdade
1. Grave 6–15 segundos da voz que você quer (áudio limpo)
2. No demo, vá na aba **"Clonar voz"**
3. Envie o áudio + o texto
4. A API gera a fala com a voz clonada

## Modelos

| Modelo | Quando usar | Variável de ambiente |
|--------|-------------|----------------------|
| `tts_models/pt/cv/vits` (padrão) | Leve, bom pro plano free | (já é o default) |
| `tts_models/multilingual/multi-dataset/xtts_v2` | Melhor qualidade + troca de voz + clonagem | `TTS_MODEL_NAME=tts_models/multilingual/multi-dataset/xtts_v2` |

Para ativar o XTTS (recomendado se quiser mudar a voz dela):

```bash
# No Railway / Fly.io, defina a variável de ambiente:
TTS_MODEL_NAME=tts_models/multilingual/multi-dataset/xtts_v2
```

> ⚠️ XTTS usa mais memória (~2 GB). No plano free do Railway pode precisar de upgrade ou de uma instância com mais RAM.

## Deploy no Railway

1. Conecte este repositório no [railway.app](https://railway.app)
2. Defina a variável `TTS_MODEL_NAME` se quiser XTTS
3. Porta **8000**
4. Pronto. Acesse `/demo` na URL pública

## Rodando local

```bash
docker build -t voice-api .
docker run -p 8000:8000 -e TTS_MODEL_NAME=tts_models/multilingual/multi-dataset/xtts_v2 voice-api
```

Depois abra: http://localhost:8000/demo

## Licença

Código: MIT  
Modelos: ver licenças do Coqui TTS (VITS = permissiva, XTTS = CPML não-comercial)
