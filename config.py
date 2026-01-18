"""
Конфигурация приложения
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

# Базовая директория проекта
BASE_DIR = Path(__file__).parent

# Telegram Bot
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Database
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./storage/bot.db")

# CosyVoice Model
COSYVOICE_MODEL_PATH = Path(os.getenv("COSYVOICE_MODEL_PATH", "./models/CosyVoice3-0.5B"))
DEVICE = os.getenv("DEVICE", "mps")  # mps для Apple Silicon, cpu для Intel Mac

# Storage
STORAGE_PATH = Path(os.getenv("STORAGE_PATH", "./storage"))
VOICE_SAMPLES_PATH = Path(os.getenv("VOICE_SAMPLES_PATH", "./storage/voice_samples"))
GENERATED_PATH = Path(os.getenv("GENERATED_PATH", "./storage/generated"))

# Audio Constraints
MAX_AUDIO_DURATION = int(os.getenv("MAX_AUDIO_DURATION", "20"))  # секунды
MIN_AUDIO_DURATION = int(os.getenv("MIN_AUDIO_DURATION", "3"))   # секунды
MAX_TEXT_LENGTH = int(os.getenv("MAX_TEXT_LENGTH", "500"))       # символы
SAMPLE_RATE = int(os.getenv("SAMPLE_RATE", "16000"))            # Гц
MIN_GENERATED_DURATION = float(os.getenv("MIN_GENERATED_DURATION", "0.5"))  # Минимальная длительность генерации

# Speech Generation Quality
SPEECH_SPEED = float(os.getenv("SPEECH_SPEED", "0.95"))          # 0.5-2.0 (ниже = лучше качество)
TEXT_SPLIT_LENGTH = int(os.getenv("TEXT_SPLIT_LENGTH", "100"))  # Разбивать текст на части по N символов
ADD_PAUSES = os.getenv("ADD_PAUSES", "true").lower() == "true"  # Добавлять паузы между частями
PAUSE_DURATION = float(os.getenv("PAUSE_DURATION", "0.3"))      # Длительность паузы в секундах

# Audio Volume
AUDIO_VOLUME_BOOST = float(os.getenv("AUDIO_VOLUME_BOOST", "1.3"))  # Усиление громкости (1.0-2.0)
NORMALIZE_ALL_AUDIO = os.getenv("NORMALIZE_ALL_AUDIO", "true").lower() == "true"  # Нормализовать все аудио

# Language Settings
TTS_LANGUAGE = os.getenv("TTS_LANGUAGE", "ru")  # Язык генерации: ru, en, zh, ja, ko и т.д.
INSTRUCT_TEXT = os.getenv("INSTRUCT_TEXT", "You are a helpful assistant. Speak only in Russian language.<|endofprompt|>")  # Инструкция для модели

# Performance
MAX_GENERATIONS_PER_MINUTE = int(os.getenv("MAX_GENERATIONS_PER_MINUTE", "5"))
ENABLE_CACHE = os.getenv("ENABLE_CACHE", "true").lower() == "true"

# Создаем необходимые директории
STORAGE_PATH.mkdir(parents=True, exist_ok=True)
VOICE_SAMPLES_PATH.mkdir(parents=True, exist_ok=True)
GENERATED_PATH.mkdir(parents=True, exist_ok=True)


def validate_config():
    """Валидация конфигурации при запуске"""
    if not TELEGRAM_BOT_TOKEN:
        raise ValueError("TELEGRAM_BOT_TOKEN не установлен в .env файле")
    
    if not COSYVOICE_MODEL_PATH.exists():
        print(f"⚠️  Внимание: путь к модели CosyVoice не найден: {COSYVOICE_MODEL_PATH}")
        print("Пожалуйста, скачайте модель и укажите правильный путь в .env")
    
    return True
