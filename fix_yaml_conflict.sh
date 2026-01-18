#!/bin/bash

# Исправление конфликта YAML библиотек

echo "🔧 Исправление конфликта YAML..."

if [[ -z "$VIRTUAL_ENV" ]]; then
    echo "⚠️  venv не активирован!"
    exit 1
fi

echo "Текущие YAML пакеты:"
pip list | grep -i yaml

echo ""
echo "Удаляю ruamel.yaml если установлен..."
pip uninstall -y ruamel.yaml ruamel.yaml.clib 2>/dev/null || echo "ruamel.yaml не был установлен"

echo ""
echo "Переустанавливаю PyYAML..."
pip uninstall -y PyYAML
pip install PyYAML==6.0.1

echo ""
echo "Переустанавливаю HyperPyYAML..."
pip uninstall -y HyperPyYAML
pip install HyperPyYAML==1.2.2

echo ""
echo "✅ Готово! YAML пакеты:"
pip list | grep -i yaml

echo ""
echo "Перезапустите бота: python run.py"
