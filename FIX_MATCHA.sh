#!/bin/bash

# Установка Matcha-TTS для CosyVoice

echo "🎵 Установка Matcha-TTS..."
echo ""

if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  venv не активирован!"
    echo "Активируйте: source venv/bin/activate"
    exit 1
fi

MATCHA_PATH="/Users/egorhh/csvoice/third_party/CosyVoice/third_party/Matcha-TTS"

if [ ! -d "$MATCHA_PATH" ]; then
    echo "❌ Matcha-TTS submodule не найден!"
    echo "Попробуйте: cd third_party/CosyVoice && git submodule update --init --recursive"
    exit 1
fi

echo "✅ Matcha-TTS найден в $MATCHA_PATH"
echo ""
echo "Добавляю Matcha-TTS в Python path через pip..."

# Устанавливаем Matcha-TTS в editable mode
cd "$MATCHA_PATH"
pip install -e . --quiet

echo ""
echo "✅ Matcha-TTS установлен!"
echo ""
echo "Перезапустите бота: python run.py"
