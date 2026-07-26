# VaaniAI 🤖

A multilingual WhatsApp AI assistant supporting Hindi, Marathi, English and more.
Built to mirror the architecture of production WhatsApp AI systems like Meta AI.

## What this does
- Receives WhatsApp messages via Meta Cloud API webhook
- Routes text, voice, and image messages to the right handler
- Responds in the user's language using an LLM
- Supports voice note input/output and image analysis

## Tech Stack
- **Backend:** FastAPI + Uvicorn
- **Tunnel (dev):** Cloudflare Tunnel
- **LLM:** Google Gemini Flash (coming soon)
- **Voice:** OpenAI Whisper + IndicTTS (coming soon)
- **Deployment:** Railway (coming soon)

