#!/bin/bash

# Установка ВСЕХ недостающих зависимостей для CosyVoice одной командой

echo "📦 Установка ВСЕХ недостающих зависимостей..."
echo ""

if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  venv не активирован!"
    echo "Активируйте: source venv/bin/activate"
    exit 1
fi

echo "Устанавливаю все недостающие пакеты для CosyVoice..."
echo "(это займёт 3-5 минут)"
echo ""

# Устанавливаем все сразу
pip install \
    openai-whisper==20231117 \
    conformer==0.3.2 \
    modelscope==1.18.0 \
    diffusers==0.29.0 \
    lightning==2.2.4 \
    rich==13.7.1 \
    --quiet

echo ""
echo "✅ Все зависимости установлены!"
echo ""
echo "Установленные пакеты:"
pip list | grep -E "whisper|conformer|modelscope|diffusers|lightning" || true

echo ""
echo "Перезапустите бота: python run.py"
