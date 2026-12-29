# Vevivo AI

A serverless Telegram AI assistant with a chat-style Mini App. It classifies text requests by complexity, routes them across configured providers, and preserves conversation history.

## Features

- Automatic model selection and provider fallback for text conversations.
- A Telegram Mini App with separate saved chats and a familiar chat interface.
- Photo understanding through the available vision providers.
- Telegram support for PDFs, Word and PowerPoint text extraction, TXT, Markdown, CSV, voice messages, audio, videos, and video notes through compatible model routes.
- A concise, sarcastic Russian-speaking assistant persona with a short-term conversation context.
- Cloudflare Workers webhook deployment, with Workers KV for history and provider cooldowns.
- No image generation.

Audio and video analysis uses the provider route configured for those media types. Provider availability and free quotas can change, so a temporary model outage can interrupt a request.

## Deployment

Follow the [Cloudflare Worker setup guide](cloudflare/README.md). Configure Telegram and AI API keys as Cloudflare secrets; never commit tokens or API keys.

## Project structure

| Path | Purpose |
| --- | --- |
| `src/index.js` | Telegram webhook, provider routing, media handling, and Mini App API |
| `public/index.html` | Telegram Mini App interface |
| `cloudflare/README.md` | Deployment and Cloudflare configuration |

