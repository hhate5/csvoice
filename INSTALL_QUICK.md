# 🚀 Быстрая установка CosyVoice Bot

## Шаг 1: Подготовка

```bash
# Клонируйте проект
git clone <your-repo>
cd csvoice

# Установите FFmpeg
brew install ffmpeg

# Создайте виртуальное окружение
python3 -m venv venv
source venv/bin/activate
```

## Шаг 2: Установка зависимостей

```bash
# Установите Python пакеты
pip install --upgrade pip
pip install -r requirements.txt
```

## Шаг 3: Установка CosyVoice

```bash
# Клонируйте CosyVoice
mkdir -p third_party
git clone https://github.com/FunAudioLLM/CosyVoice.git third_party/CosyVoice

# Установите CosyVoice
cd third_party/CosyVoice
pip install -e .
cd ../..
```

## Шаг 4: Скачайте модель

**Простой способ (через ModelScope):**

```bash
pip install modelscope
python -c "from modelscope import snapshot_download; snapshot_download('iic/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')"
```

**Или через Hugging Face:**

```bash
pip install huggingface-hub
python -c "from huggingface_hub import snapshot_download; snapshot_download('FunAudioLLM/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')"
```

## Шаг 5: Настройка бота

```bash
# Создайте .env файл
cp .env.example .env

# Отредактируйте .env и добавьте токен бота
# (получите токен у @BotFather в Telegram)
nano .env
```

Добавьте в `.env`:
```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
```

## Шаг 6: Запуск

```bash
# Активируйте окружение (если еще не активировано)
source venv/bin/activate

# Запустите бота
python run.py
```

## ✅ Готово!

Откройте вашего бота в Telegram и отправьте `/start`

---

## 🆘 Если что-то не работает

1. **FFmpeg не найден**: `brew install ffmpeg`
2. **Python < 3.10**: обновите Python
3. **MPS недоступен**: измените `DEVICE=cpu` в `.env`
4. **Модель не загрузилась**: проверьте `ls models/CosyVoice3-0.5B/`

Подробная документация в [README.md](README.md)
