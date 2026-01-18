#!/bin/bash

# Полная переустановка проекта - решает ВСЕ проблемы

set -e

echo "🔄 ПОЛНАЯ ПЕРЕУСТАНОВКА CSVOICE BOT"
echo "======================================"
echo ""

# Проверка директории
if [ ! -f "requirements.txt" ]; then
    echo "❌ Запустите скрипт из директории /Users/egorhh/csvoice"
    exit 1
fi

echo "📍 Текущая директория: $(pwd)"
echo ""

# Остановка бота если запущен
echo "⚠️  Убедитесь что бот остановлен (Ctrl+C в другом терминале)"
read -p "Нажмите Enter для продолжения..."

# Деактивация venv если активен
echo "1️⃣  Деактивация старого venv..."
deactivate 2>/dev/null || true

# Удаление старого venv
echo "2️⃣  Удаление старого venv..."
if [ -d "venv" ]; then
    rm -rf venv
    echo "   ✅ Старый venv удален"
else
    echo "   ⚠️  venv не найден (это нормально)"
fi

# Создание нового venv
echo "3️⃣  Создание нового чистого venv..."
python3 -m venv venv
echo "   ✅ Новый venv создан"

# Активация нового venv
echo "4️⃣  Активация venv..."
source venv/bin/activate
echo "   ✅ venv активирован"

# Обновление pip
echo "5️⃣  Обновление pip..."
pip install --upgrade pip --quiet
echo "   ✅ pip обновлен"

# Установка основных зависимостей
echo "6️⃣  Установка зависимостей из requirements.txt..."
echo "   (это займет 3-5 минут, подождите...)"
pip install -r requirements.txt --quiet
echo "   ✅ Основные зависимости установлены"

# Установка дополнительных зависимостей
echo "7️⃣  Установка дополнительных зависимостей..."
pip install openai-whisper==20231117 --quiet
pip install conformer==0.3.2 --quiet  
pip install modelscope==1.18.0 --quiet
echo "   ✅ Дополнительные зависимости установлены"

# Проверка установленных пакетов
echo ""
echo "✅ УСТАНОВКА ЗАВЕРШЕНА!"
echo ""
echo "📦 Установленные ключевые пакеты:"
pip list | grep -E "aiogram|torch|transformers|hyperpyyaml|ruamel|PyYAML|whisper|modelscope" || true

echo ""
echo "======================================"
echo "🚀 ГОТОВО К ЗАПУСКУ!"
echo "======================================"
echo ""
echo "Выполните в этом терминале:"
echo "  python run.py"
echo ""
echo "Или закройте этот терминал и в новом:"
echo "  cd /Users/egorhh/csvoice"
echo "  source venv/bin/activate"
echo "  python run.py"
echo ""
