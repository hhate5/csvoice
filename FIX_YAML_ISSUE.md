# 🔧 Исправление ошибки YAML (max_depth)

## Проблема

```
AttributeError: 'Loader' object has no attribute 'max_depth'
```

HyperPyYAML не установлен в виртуальном окружении!

## ✅ БЫСТРОЕ РЕШЕНИЕ

```bash
# Ctrl+C для остановки бота

source venv/bin/activate

pip install HyperPyYAML==1.2.2 PyYAML==6.0.1

python run.py
```

## 📋 Что происходит

- **HyperPyYAML** - это библиотека для чтения конфигурационных файлов CosyVoice
- CosyVoice хранит все настройки модели в YAML файлах
- Без HyperPyYAML модель не может загрузить свою конфигурацию

## 🎯 После установки

Бот сможет:
- ✅ Прочитать конфигурацию CosyVoice
- ✅ Загрузить модель
- ✅ Начать работать с вашим голосом

## ⚡ Одной командой

Остановите бота и выполните:

```bash
source venv/bin/activate && pip install HyperPyYAML==1.2.2 PyYAML==6.0.1 && python run.py
```

Готово! 🚀
