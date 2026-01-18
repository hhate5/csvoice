#!/bin/bash

# Установка недостающих зависимостей для CosyVoice

echo "📦 Установка недостающих зависимостей..."

# Проверка активации venv
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  Виртуальное окружение не активировано!"
    echo "Выполните: source venv/bin/activate"
    exit 1
fi

# Установка OpenAI Whisper
echo "🔊 Устанавливаю OpenAI Whisper..."
pip install openai-whisper==20231117

# Установка дополнительных зависимостей
echo "📦 Устанавливаю дополнительные зависимости..."
pip install conformer==0.3.2
pip install HyperPyYAML==1.2.2

# Опционально (могут не понадобиться, но лучше установить)
echo "🔧 Устанавливаю опциональные зависимости..."
pip install pyworld==0.3.4 || echo "⚠️  pyworld не установлен (не критично)"
pip install modelscope==1.18.0 || echo "⚠️  modelscope не установлен (не критично)"

echo ""
echo "✅ Установка завершена!"
echo ""
echo "Следующий шаг: перезапустите бота"
echo "  Ctrl+C для остановки"
echo "  python run.py для запуска"
