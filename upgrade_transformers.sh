#!/bin/bash

# Обновление transformers до версии с поддержкой Qwen2

echo "🔄 Обновление transformers..."

# Проверка активации venv
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  Виртуальное окружение не активировано!"
    echo "Выполните: source venv/bin/activate"
    exit 1
fi

echo "Текущая версия transformers:"
pip show transformers | grep Version || echo "transformers не установлен"

echo ""
echo "Обновляю transformers до версии с поддержкой Qwen2..."

# Обновляем transformers (Qwen2 поддерживается с версии 4.37.0+)
pip install --upgrade transformers==4.44.2

echo ""
echo "✅ Обновление завершено!"
echo ""
echo "Новая версия transformers:"
pip show transformers | grep Version

echo ""
echo "Следующий шаг: перезапустите бота"
echo "  Ctrl+C для остановки"
echo "  python run.py для запуска"
