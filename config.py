"""Настройки читаются из переменных окружения, секреты сюда не добавлять."""
import os

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
ADMINS = [int(value) for value in os.getenv("BOT_ADMIN_IDS", "1831770504").split(",") if value.strip().isdigit()]
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
