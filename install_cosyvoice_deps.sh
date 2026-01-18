#!/bin/bash

# Установка зависимостей CosyVoice для Python 3.9

set -e

echo "📦 Установка зависимостей CosyVoice для Python 3.9..."

# Активируем venv если не активирован
if [[ -z "$VIRTUAL_ENV" ]]; then
    if [ -d "venv" ]; then
        source venv/bin/activate
    else
        echo "❌ Виртуальное окружение не найдено. Запустите: source venv/bin/activate"
        exit 1
    fi
fi

# Устанавливаем необходимые зависимости для CosyVoice
# (только те, которые нужны для inference и совместимы с Python 3.9)

echo "Устанавливаю базовые зависимости..."
pip install conformer==0.3.2
pip install HyperPyYAML==1.2.2
pip install pyworld==0.3.4
pip install modelscope==1.18.0 || echo "⚠️  modelscope может не установиться, но это не критично"

echo "Устанавливаю wetext (для текстовой обработки)..."
pip install wetext==0.0.4 || pip install git+https://github.com/wenet-e2e/WeTextProcessing.git || echo "⚠️  wetext не установлен, продолжаем..."

echo "Устанавливаю дополнительные утилиты..."
pip install gdown==5.1.0
pip install wget==3.2

echo "✅ Основные зависимости CosyVoice установлены!"
echo ""
echo "Примечания:"
echo "- Не все зависимости из оригинального requirements.txt установлены"
echo "- Установлены только те, что нужны для inference"
echo "- Некоторые пакеты (deepspeed, tensorrt) пропущены т.к. не нужны для macOS"
echo ""
echo "Следующий шаг: скачайте модель с помощью python download_model.py"
