# Vevivo AI

A sarcastic Telegram AI assistant with a chat-style Mini App. The Cloudflare Worker version routes text requests by complexity, keeps conversation history, and falls back between configured text and vision providers when available.

## Features

- Short-context conversations with an irreverent Russian-speaking assistant.
- Complexity-based model selection and automatic fallback across Groq, Gemini, OpenRouter Free, and Cloudflare Workers AI.
- Cloudflare Workers AI offers GLM 4.7 Flash, Gemma 4 26B, Qwen 2.5 Coder 32B, Llama 3.3 70B, and Qwen 3.8 27B routes through one binding. They share the Workers Free daily allocation; quota exhaustion pauses those routes and falls back to other configured providers.
- A Telegram Mini App with separate saved chats and photo input.
- A numeric-ID-protected admin panel for provider status, active provider selection, and cooldown reset.
- Telegram support for photos, PDFs, Word and PowerPoint text, TXT, Markdown, CSV, voice messages, audio, videos, and video notes through compatible provider routes.
- Cloudflare Workers webhook deployment with D1 chat history and lazy migration from the legacy KV namespace.
- The bot does not generate images.

Free provider quotas and media support vary. Voice and video use their configured multimodal provider route and may be unavailable during provider outages.

## Run the Python prototype locally

The repository also keeps the original Python long-polling prototype in `main.py`. It uses Groq for text replies and requires one running process per Telegram bot token.

1. Revoke any Telegram token that has been shared or committed. Create a fresh token in BotFather and store it only in environment variables.
2. Create a Groq API key and keep it out of GitHub.
3. Set your Telegram admin ID in `BOT_ADMIN_IDS` if you need the prototype's admin commands.

Create an environment and install dependencies:

```bash
python -m venv .venv
python -m pip install -r requirements.txt
```

Linux/macOS:

```bash
export TELEGRAM_BOT_TOKEN='your-new-token-from-BotFather'
export GROQ_API_KEY='your-Groq-key'
export BOT_ADMIN_IDS='your-Telegram-user-ID'
python main.py
```

PowerShell:

```powershell
$env:TELEGRAM_BOT_TOKEN = 'your-new-token-from-BotFather'
$env:GROQ_API_KEY = 'your-Groq-key'
$env:BOT_ADMIN_IDS = 'your-Telegram-user-ID'
python main.py
```

The Python prototype defaults to `openai/gpt-oss-20b`. To use another model available to your Groq account, set `GROQ_MODEL`.

## Deploy the serverless version

For the version used by the Cloudflare-hosted bot and Mini App, follow the [Cloudflare Worker setup guide](cloudflare/README.md). Configure the Telegram and AI API keys as Cloudflare secrets. Do not run the Python polling prototype at the same time with the same bot token as the webhook deployment.

## Project structure

| Path | Purpose |
| --- | --- |
| `main.py` | Original Python Telegram long-polling prototype |
| `src/index.js` | Cloudflare Worker webhook, provider routing, media handling, and Mini App API |
| `public/index.html` | Telegram Mini App |
| `config.py` | Environment-variable settings for the Python prototype |
| `requirements.txt` | Python prototype dependencies |
| `cloudflare/README.md` | Serverless deployment and Cloudflare configuration |
