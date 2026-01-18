#!/bin/bash

# Обновление ruamel.yaml до версии с поддержкой max_depth

echo "🔧 Исправление версии ruamel.yaml..."
echo ""

if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  venv не активирован!"
    echo "Активируйте: source venv/bin/activate"
    exit 1
fi

echo "Текущая версия ruamel.yaml:"
pip show ruamel.yaml | grep Version

echo ""
echo "Обновляю ruamel.yaml до версии с max_depth..."

# Обновляем до конкретной рабочей версии
pip install --upgrade "ruamel.yaml==0.18.6"

echo ""
echo "Новая версия:"
pip show ruamel.yaml | grep Version

echo ""
echo "✅ Готово! Перезапустите бота: python run.py"
