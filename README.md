<<<<<<< HEAD
# CogCompass (omni-chat)

Streamlit chat app for asking questions about video/audio. Media (uploaded or pulled from S3) is sent as base64 to any OpenAI-compatible multimodal endpoint (e.g. a local vLLM server), and answers are streamed back.

## Features
- Upload `.mp4`, `.wav`, `.mp3` or browse/select files from an S3 bucket
- Editable system prompt (default in `prompts/system.txt`) and extra context
- Temperature / max-token controls, streaming responses
- Total media size capped by `MAX_MEDIA_MB`

## Setup
```bash
pip install -r requirements.txt
cp .env.example .env   # then export the variables (the app reads os.environ)
streamlit run app.py
```

Docker:
```bash
docker build -t cogcompass .
docker run -p 8501:8501 --env-file .env cogcompass
```
Note: the Dockerfile binds Streamlit to `127.0.0.1`; change `--server.address` to `0.0.0.0` to reach it from the host.

## Configuration
| Variable | Default | Purpose |
|---|---|---|
| `MODEL_BASE_URL` | `http://127.0.0.1:8000/v1` | OpenAI-compatible endpoint |
| `MODEL_ID` | first model served | Model name |
| `MODEL_API_KEY` | `EMPTY` | API key |
| `S3_BUCKET` / `S3_PREFIX` | – | Enables S3 browsing (uses standard AWS credentials) |
| `AWS_DEFAULT_REGION` | `us-east-1` | AWS region |
| `MAX_MEDIA_MB` | `50` | Combined media size limit |

## Layout
- `app.py` – Streamlit UI
- `services/inference.py` – builds multimodal messages, streams model output
- `services/storage.py` – S3 listing and size-limited download
- `preprocessing/` – ffmpeg helpers (audio/video extraction, side-by-side merge, m4a→wav). Contain hardcoded local paths; edit before use. Requires `ffmpeg`.
- `data/` – sample session media
=======
# CogCompass_Omni
>>>>>>> 52adc2582935b8a247bf695495585ea717fb89ad
