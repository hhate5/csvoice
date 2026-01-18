# 🔧 Исправление ошибки Qwen2ForCausalLM

## Проблема

```
ImportError: cannot import name 'Qwen2ForCausalLM' from 'transformers'
```

CosyVoice3 использует модель Qwen2, которая поддерживается только в новых версиях библиотеки `transformers`.

## ✅ Решение

Нужно обновить `transformers` до версии 4.37.0 или выше.

### Вариант 1: Автоматическое обновление (рекомендуется)

```bash
# Остановите бота (Ctrl+C)
source venv/bin/activate

# Запустите скрипт обновления
./upgrade_transformers.sh

# Перезапустите бота
python run.py
```

### Вариант 2: Ручное обновление

```bash
# Остановите бота (Ctrl+C)
source venv/bin/activate

# Обновите transformers
pip install --upgrade transformers==4.44.2

# Перезапустите бота
python run.py
```

## 📊 Что изменилось

**Было:**
- transformers==4.36.0 (без поддержки Qwen2)

**Стало:**
- transformers==4.44.2 (с поддержкой Qwen2)

## 🔍 Почему Qwen2?

CosyVoice3 использует Qwen2 (от Alibaba) как языковую модель для:
- Обработки текста
- Понимания контекста
- Генерации более естественной интонации

## ⚠️ Совместимость с Python 3.9

Версия transformers==4.44.2 **совместима** с Python 3.9, так что проблем не будет!

## ✅ После обновления

Бот сможет:
- ✅ Загрузить модель CosyVoice3
- ✅ Использовать Qwen2 для обработки текста
- ✅ Генерировать речь с вашим голосом

## 🚀 Полная последовательность

```bash
# 1. Остановить бота
Ctrl+C

# 2. Активировать venv
source venv/bin/activate

# 3. Обновить transformers
pip install --upgrade transformers==4.44.2

# 4. Перезапустить
python run.py
```

Обновление займет 1-2 минуты. После этого всё заработает! 🎉

## 📝 Примечание

Файл `requirements.txt` уже обновлен, поэтому при следующей установке с нуля правильная версия установится автоматически.
