# 🎙️ CosyVoice Telegram Bot

Telegram-бот для клонирования голоса с использованием модели CosyVoice3. Отправьте образец своего голоса, а затем любой текст - и бот сгенерирует речь вашим голосом!

## ✨ Возможности

- 🎤 **Клонирование голоса** из короткого аудио образца (5-20 секунд)
- 🗣️ **Генерация речи** вашим голосом по любому тексту
- 💾 **Сохранение образцов** для повторного использования
- 🚀 **Оптимизация для Apple Silicon** - использование MPS для ускорения
- 🔒 **Полная приватность** - все работает локально на вашем Mac

## 📋 Требования

### Система
- macOS с Apple Silicon (M1/M2/M3/M4) или Intel
- 16GB RAM (рекомендуется)
- 20GB свободного места на диске
- Python 3.10 или выше

### Программное обеспечение
- Homebrew (для установки FFmpeg)
- Git

## 🚀 Установка

### 1. Клонируйте репозиторий

```bash
git clone <your-repo-url>
cd csvoice
```

### 2. Установите FFmpeg

```bash
brew install ffmpeg
```

### 3. Создайте виртуальное окружение Python

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Установите зависимости

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Установите CosyVoice

Клонируйте репозиторий CosyVoice:

```bash
mkdir -p third_party
cd third_party
git clone https://github.com/FunAudioLLM/CosyVoice.git
cd CosyVoice
pip install -e .
cd ../..
```

### 6. Скачайте модель CosyVoice3

Скачайте предобученную модель CosyVoice3-0.5B:

**Вариант 1: ModelScope (рекомендуется для Китая)**
```bash
# Установите ModelScope SDK
pip install modelscope

# Скачайте модель
python -c "from modelscope import snapshot_download; snapshot_download('iic/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')"
```

**Вариант 2: Hugging Face**
```bash
# Установите huggingface-hub
pip install huggingface-hub

# Скачайте модель
python -c "from huggingface_hub import snapshot_download; snapshot_download('FunAudioLLM/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')"
```

**Вариант 3: Ручная загрузка**

Скачайте модель вручную с:
- [ModelScope](https://www.modelscope.cn/models/iic/CosyVoice-300M)
- [Hugging Face](https://huggingface.co/FunAudioLLM/CosyVoice-300M)

Распакуйте в директорию `./models/CosyVoice3-0.5B/`

### 7. Настройте бота Telegram

1. Создайте бота через [@BotFather](https://t.me/BotFather)
2. Получите токен бота
3. Скопируйте `.env.example` в `.env`:

```bash
cp .env.example .env
```

4. Отредактируйте `.env` и добавьте токен:

```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

### 8. Проверьте структуру проекта

После всех шагов структура должна выглядеть так:

```
csvoice/
├── bot/
├── cosyvoice_service/
├── database/
├── storage/
├── models/
│   └── CosyVoice3-0.5B/
│       ├── config.json
│       ├── model.pt
│       └── ...
├── third_party/
│   └── CosyVoice/
├── requirements.txt
├── .env
└── run.py
```

## 🎮 Запуск

### Активируйте виртуальное окружение

```bash
source venv/bin/activate
```

### Запустите бота

```bash
python run.py
```

При первом запуске модель будет загружена в память (это займет 10-15 секунд).

Вы увидите сообщение:
```
✅ База данных инициализирована
✅ Бот готов к работе!
```

## 📱 Использование

### 1. Добавление голоса

1. Откройте бота в Telegram
2. Отправьте `/start`
3. Нажмите "🎤 Добавить голос"
4. Запишите и отправьте голосовое сообщение:
   - Длительность: 5-20 секунд
   - Говорите четко и естественно
   - Без фонового шума
   - Пример текста: "Привет, это мой голос. Я хочу создать его копию для генерации речи."

### 2. Генерация речи

После успешного добавления голоса просто отправьте боту любой текст (до 500 символов), и он сгенерирует аудио вашим голосом!

### 3. Управление голосами

- `/my_voices` - посмотреть все сохраненные голоса
- Можно сохранить несколько образцов и переключаться между ними
- Удаление голосов через кнопки в списке

## ⚙️ Команды бота

- `/start` - Начало работы и информация
- `/add_voice` - Добавить новый образец голоса
- `/my_voices` - Список сохраненных голосов
- `/help` - Справка по использованию

## 🔧 Настройки

Все настройки находятся в файле `.env`:

```env
# Telegram Bot
TELEGRAM_BOT_TOKEN=your_token

# CosyVoice Model
COSYVOICE_MODEL_PATH=./models/CosyVoice3-0.5B
DEVICE=mps  # mps для Apple Silicon, cpu для Intel

# Audio
MAX_AUDIO_DURATION=20  # макс длительность образца (сек)
MIN_AUDIO_DURATION=3   # мин длительность образца (сек)
MAX_TEXT_LENGTH=500    # макс длина текста для генерации

# Performance
MAX_GENERATIONS_PER_MINUTE=5  # лимит генераций на пользователя
```

## 📊 Производительность

На Apple Silicon (M1/M2/M3) с 16GB RAM:

- **Загрузка модели**: 10-15 секунд (один раз при старте)
- **Регистрация голоса**: 5-10 секунд
- **Генерация 10 сек аудио**: 15-30 секунд
- **Использование памяти**: 6-8 GB во время генерации

На Intel Mac производительность будет ниже (только CPU).

## 🐛 Решение проблем

### Ошибка "CosyVoice не найден"

Убедитесь, что вы клонировали репозиторий CosyVoice в `third_party/CosyVoice/` и установили его:

```bash
cd third_party/CosyVoice
pip install -e .
```

### Ошибка "Модель не найдена"

Проверьте, что модель скачана в правильную директорию:

```bash
ls -la models/CosyVoice3-0.5B/
```

Должны быть файлы: `config.json`, `model.pt`, и другие.

### MPS недоступен

Если получаете ошибку про MPS, измените в `.env`:

```env
DEVICE=cpu
```

### FFmpeg не найден

Установите FFmpeg:

```bash
brew install ffmpeg
```

### Ошибки с зависимостями

Попробуйте переустановить:

```bash
pip install --force-reinstall -r requirements.txt
```

## 💡 Советы для лучшего качества

### Запись образца голоса:
- 📍 Записывайте в тихом месте без эха
- 🎤 Используйте хороший микрофон (AirPods подойдут)
- 🗣️ Говорите естественно, не спешите
- 📏 Оптимальная длина: 10-15 секунд
- 📝 Говорите полными предложениями

### Генерация текста:
- Для русского языка лучше использовать кириллицу
- Избегайте сложных аббревиатур
- Правильная пунктуация улучшает интонацию

## 📝 Структура проекта

```
csvoice/
├── bot/                      # Telegram бот
│   ├── main.py              # Точка входа
│   ├── handlers.py          # Обработчики сообщений
│   ├── states.py            # FSM состояния
│   └── keyboards.py         # Клавиатуры
├── cosyvoice_service/       # Сервис генерации
│   ├── voice_cloner.py      # Работа с CosyVoice
│   └── audio_processor.py   # Обработка аудио
├── database/                # База данных
│   ├── models.py            # SQLAlchemy модели
│   └── db.py                # Подключение
├── storage/                 # Хранилище файлов
│   ├── voice_samples/       # Образцы голосов
│   ├── generated/           # Сгенерированные аудио
│   └── bot.db              # SQLite база
├── models/                  # Веса моделей
│   └── CosyVoice3-0.5B/
├── third_party/             # Внешние зависимости
│   └── CosyVoice/
├── config.py               # Конфигурация
├── requirements.txt        # Python зависимости
├── .env                    # Переменные окружения
└── run.py                  # Запуск бота
```

## 🔒 Приватность

Все данные обрабатываются локально на вашем компьютере:
- Голосовые образцы хранятся в `storage/voice_samples/`
- База данных SQLite в `storage/bot.db`
- Никакие данные не отправляются на внешние серверы (кроме Telegram API)

## 📄 Лицензия

Этот проект использует CosyVoice под лицензией Apache-2.0.

## 🙏 Благодарности

- [CosyVoice](https://github.com/FunAudioLLM/CosyVoice) - отличная модель для клонирования голоса
- [aiogram](https://github.com/aiogram/aiogram) - современный фреймворк для Telegram ботов

## 📞 Поддержка

Если у вас возникли проблемы:
1. Проверьте раздел "Решение проблем" выше
2. Убедитесь, что все зависимости установлены
3. Проверьте логи бота для деталей ошибки

---

**Важно**: Используйте только свой собственный голос или получите разрешение от человека перед клонированием его голоса. Уважайте права других людей!
