# ☢️ РАДИКАЛЬНОЕ РЕШЕНИЕ YAML ПРОБЛЕМЫ

## 🔍 Диагноз

PyYAML и ruamel.yaml конфликтуют на уровне namespace! 
PyYAML пытается использовать код из ruamel.yaml.

## ✅ РЕШЕНИЕ - Пересоздание venv

Единственный надёжный способ - чистый venv:

```bash
# 1. Остановите бота (Ctrl+C)

# 2. Деактивируйте и удалите старый venv
cd /Users/egorhh/csvoice
deactivate
rm -rf venv

# 3. Создайте новый venv
python3 -m venv venv
source venv/bin/activate

# 4. Обновите pip
pip install --upgrade pip

# 5. Установите зависимости
pip install -r requirements.txt

# 6. Установите дополнительные зависимости для CosyVoice
pip install openai-whisper==20231117
pip install conformer==0.3.2

# 7. Запустите
python run.py
```

## ⚡ Почему это поможет?

- Чистый venv без конфликтов
- Правильный порядок установки пакетов
- Нет legacy пакетов которые мешают

## 📋 Копируйте и выполняйте по шагам:

```bash
# Шаг 1: Остановить бота
# Ctrl+C

# Шаг 2: Пересоздать venv
cd /Users/egorhh/csvoice
deactivate 2>/dev/null
rm -rf venv
python3 -m venv venv
source venv/bin/activate

# Шаг 3: Установить всё заново
pip install --upgrade pip
pip install -r requirements.txt
pip install openai-whisper==20231117 conformer==0.3.2

# Шаг 4: Запустить
python run.py
```

## ✅ Это должно работать!

Займёт 5-10 минут, но решит все проблемы с YAML раз и навсегда.

---

## 🔧 Альтернатива (если не хотите пересоздавать venv)

Попробуйте удалить оба пакета и установить ТОЛЬКО ruamel.yaml:

```bash
source venv/bin/activate
pip uninstall -y PyYAML ruamel.yaml
pip install "ruamel.yaml==0.18.6"
pip install HyperPyYAML==1.2.2 --no-deps
python run.py
```

Но пересоздание venv - более надёжно! 🎯
