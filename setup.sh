#!/bin/bash

# Скрипт автоматической установки CosyVoice Telegram Bot

set -e

echo "🚀 Установка CosyVoice Telegram Bot"
echo "===================================="

# Проверка macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "⚠️  Этот скрипт предназначен для macOS"
    exit 1
fi

# Проверка Python
echo "📍 Проверка Python..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 не найден. Установите Python 3.10+"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d " " -f 2 | cut -d "." -f 1,2)
echo "✅ Python $PYTHON_VERSION найден"

# Проверка и установка FFmpeg
echo "📍 Проверка FFmpeg..."
if ! command -v ffmpeg &> /dev/null; then
    echo "FFmpeg не найден. Устанавливаю через Homebrew..."
    if ! command -v brew &> /dev/null; then
        echo "❌ Homebrew не найден. Установите: https://brew.sh"
        exit 1
    fi
    brew install ffmpeg
else
    echo "✅ FFmpeg найден"
fi

# Создание виртуального окружения
echo "📍 Создание виртуального окружения..."
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "✅ Виртуальное окружение создано"
else
    echo "✅ Виртуальное окружение уже существует"
fi

# Активация виртуального окружения
echo "📍 Активация виртуального окружения..."
source venv/bin/activate

# Установка зависимостей
echo "📍 Установка Python зависимостей..."
pip install --upgrade pip
pip install -r requirements.txt

# Клонирование CosyVoice
echo "📍 Установка CosyVoice..."
if [ ! -d "third_party/CosyVoice" ]; then
    mkdir -p third_party
    git clone https://github.com/FunAudioLLM/CosyVoice.git third_party/CosyVoice
    cd third_party/CosyVoice
    pip install -e .
    cd ../..
    echo "✅ CosyVoice установлен"
else
    echo "✅ CosyVoice уже установлен"
fi

# Создание .env файла
echo "📍 Настройка конфигурации..."
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo "✅ Создан .env файл"
    echo ""
    echo "⚠️  ВАЖНО: Отредактируйте .env файл и добавьте TELEGRAM_BOT_TOKEN"
    echo "   Получите токен у @BotFather в Telegram"
else
    echo "✅ .env файл уже существует"
fi

# Информация о модели
echo ""
echo "===================================="
echo "📦 Осталось скачать модель CosyVoice3"
echo ""
echo "Вариант 1 (ModelScope):"
echo "  pip install modelscope"
echo "  python -c \"from modelscope import snapshot_download; snapshot_download('iic/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')\""
echo ""
echo "Вариант 2 (Hugging Face):"
echo "  pip install huggingface-hub"
echo "  python -c \"from huggingface_hub import snapshot_download; snapshot_download('FunAudioLLM/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')\""
echo ""
echo "===================================="
echo "✅ Установка завершена!"
echo ""
echo "Следующие шаги:"
echo "1. Скачайте модель (команды выше)"
echo "2. Отредактируйте .env и добавьте токен бота"
echo "3. Запустите: source venv/bin/activate && python run.py"
echo ""
