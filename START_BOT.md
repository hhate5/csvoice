# 🚀 Запуск бота - пошаговая инструкция

## ❗ ВАЖНО: Используйте правильный Python

Бот должен запускаться **ВНУТРИ виртуального окружения venv**, иначе не найдутся установленные пакеты!

## ✅ Правильная последовательность:

### 1. Откройте терминал в директории проекта

```bash
cd /Users/egorhh/csvoice
```

### 2. Активируйте виртуальное окружение

```bash
source venv/bin/activate
```

После активации вы увидите `(venv)` в начале строки:

```
(venv) egorhh@MacBook-Pro-Egor csvoice %
```

### 3. Проверьте установленные пакеты

```bash
python test_imports.py
```

Должно показать:
- ✅ aiogram
- ✅ torch
- ✅ numpy
- и другие

Если что-то показывает ❌, установите:

```bash
pip install -r requirements.txt
```

### 4. Убедитесь что токен бота добавлен

```bash
cat .env | grep TELEGRAM_BOT_TOKEN
```

Должно показать ваш токен (не `your_bot_token_here`).

### 5. Запустите бота

```bash
python run.py
```

## 🐛 Если возникают ошибки:

### Ошибка: `ModuleNotFoundError: No module named 'aiogram'`

**Причина:** venv не активирован или пакеты не установлены

**Решение:**
```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Ошибка: `No module named 'aiogram.client.default'`

**Причина:** Версия aiogram 3.3.0 имеет другой API

**Решение:** Уже исправлено в коде! Просто запустите снова.

### Ошибка: `TELEGRAM_BOT_TOKEN не установлен`

**Причина:** Токен не добавлен в .env

**Решение:**
```bash
nano .env
# Замените your_bot_token_here на реальный токен
```

### Ошибка: `CosyVoice не найден`

**Причина:** Репозиторий CosyVoice не склонирован

**Решение:**
```bash
mkdir -p third_party
git clone https://github.com/FunAudioLLM/CosyVoice.git third_party/CosyVoice
cd third_party/CosyVoice
git submodule update --init --recursive
cd ../..
```

### Ошибка: `Модель не найдена`

**Причина:** Модель CosyVoice не скачана

**Решение:**
```bash
python download_model.py
```

## 📊 Полная проверка перед запуском:

```bash
# 1. Проверка системы
python check_system.py

# 2. Проверка импортов
python test_imports.py

# 3. Если всё ОК, запуск
python run.py
```

## ✅ Успешный запуск выглядит так:

```
🚀 Запуск бота...
✅ База данных инициализирована
✅ Бот готов к работе!
INFO - Started polling
```

После этого откройте вашего бота в Telegram и отправьте `/start`!

## 🔄 Остановка бота:

Нажмите `Ctrl+C` в терминале

## 📝 Шпаргалка команд:

```bash
# Активация venv (ВСЕГДА делайте это первым!)
source venv/bin/activate

# Проверка
python test_imports.py

# Запуск
python run.py

# Остановка
Ctrl+C

# Деактивация venv (после работы)
deactivate
```

## 💡 Подсказка:

Создайте alias для быстрого запуска:

```bash
echo 'alias csvoice="cd /Users/egorhh/csvoice && source venv/bin/activate && python run.py"' >> ~/.zshrc
source ~/.zshrc
```

Теперь можно запускать просто командой: `csvoice`
