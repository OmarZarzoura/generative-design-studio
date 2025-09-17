# Generative Design Studio

Generates seamless textures and prepares assets for game engines.

## Features
- Seamless texture generator (noise/tile)
- Prompt-to-texture stub (pluggable to external API)
- Web preview (minimal HTML)
- REST API (FastAPI) + Docker + CI

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
# generate a texture
curl -X POST http://localhost:8000/generate -H "Content-Type: application/json" -d '{"prompt":"sand texture", "size": 256}'
```
