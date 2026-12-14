# Voz Realista e Expressiva

API simples de Text-to-Speech com **uma única voz** realista e com boa expressividade (entonação, pausas e emoção naturais).

Usa **Coqui XTTS-v2** com a voz **Claribel Dervla**.

## Como usar

```bash
curl -X POST http://localhost:8000/synthesize \
  -H "Content-Type: application/json" \
  -d '{"text": "Olá! Eu falo de forma natural e expressiva."}' \
  --output voz.wav
```

## Demo

Acesse `/demo` depois de subir a API.

## Deploy (Railway)

1. Conecte este repositório no [railway.app](https://railway.app)
2. Porta: **8000**
3. Pronto

> O modelo XTTS é um pouco pesado (~1.8 GB). Na primeira execução ele baixa automaticamente.

## Rodar local

```bash
docker build -t voice-api .
docker run -p 8000:8000 voice-api
```

Depois abra: http://localhost:8000/demo

## Trocar a voz (opcional)

Se quiser outra voz fixa, defina a variável de ambiente:

```bash
TTS_SPEAKER=Ana Florence
```

Algumas vozes boas do XTTS:
- Claribel Dervla (padrão)
- Ana Florence
- Daisy Studious
- Sofia Hellen
