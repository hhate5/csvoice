# 🎵 Установка FFmpeg

## Проблема

Бот не может конвертировать аудио, потому что FFmpeg не установлен:

```
❌ Ошибка конвертации аудио: [Errno 2] No such file or directory: 'ffprobe'
```

## ✅ Решение - Установка FFmpeg

FFmpeg - это обязательный инструмент для обработки аудио и видео. Устанавливаем через Homebrew:

### 1. Проверьте наличие Homebrew

```bash
brew --version
```

Если Homebrew не установлен, установите его:

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

### 2. Установите FFmpeg

```bash
brew install ffmpeg
```

Это займет 2-5 минут.

### 3. Проверьте установку

```bash
ffmpeg -version
ffprobe -version
```

Должны показать версии установленных программ.

### 4. Перезапустите бота

Если бот уже запущен, остановите его (Ctrl+C) и запустите снова:

```bash
cd /Users/egorhh/csvoice
source venv/bin/activate
python run.py
```

## ✅ После установки FFmpeg

Теперь бот сможет:
- ✅ Конвертировать голосовые сообщения из Telegram
- ✅ Обрабатывать аудиофайлы в WAV формат
- ✅ Подготавливать аудио для модели CosyVoice

## 🧪 Тест

Отправьте голосовое сообщение боту - должно работать!

## ❓ Альтернативный способ (если Homebrew не работает)

### Через MacPorts:

```bash
sudo port install ffmpeg
```

### Через бинарники:

1. Скачайте с официального сайта: https://evermeet.cx/ffmpeg/
2. Распакуйте
3. Скопируйте в /usr/local/bin/

```bash
sudo cp ffmpeg /usr/local/bin/
sudo cp ffprobe /usr/local/bin/
sudo chmod +x /usr/local/bin/ffmpeg
sudo chmod +x /usr/local/bin/ffprobe
```

## 📊 Статус установки

**До установки:**
- ❌ ffmpeg
- ❌ ffprobe

**После установки:**
- ✅ ffmpeg
- ✅ ffprobe
- ✅ Бот может обрабатывать аудио
