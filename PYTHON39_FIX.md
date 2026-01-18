# 🔧 Исправление для Python 3.9

## Проблема

У вас установлен Python 3.9.6, но некоторые пакеты требовали Python 3.10+.

## Решение

Я обновил `requirements.txt` с версиями пакетов, совместимыми с Python 3.9:

### Основные изменения:

1. **PyTorch**: 2.5.1 → 2.1.0 (совместим с Python 3.9)
2. **torchvision**: 2.5.1 → 0.16.0 (правильная версия для torch 2.1.0)
3. **torchaudio**: 2.5.1 → 2.1.0
4. Другие пакеты также откатились до совместимых версий

## Что сделано ✅

1. ✅ Создан `.env.example`
2. ✅ Создан `.env` (добавьте туда токен бота)
3. ✅ Исправлен `requirements.txt` для Python 3.9

## Установка зависимостей

Попробуйте снова:

```bash
# Активируйте виртуальное окружение
source venv/bin/activate

# Переустановите зависимости
pip install --upgrade pip
pip install -r requirements.txt
```

## Если всё ещё есть проблемы

### Вариант 1: Установка по частям (рекомендуется)

```bash
# Базовые зависимости
pip install python-dotenv aiofiles requests tqdm

# PyTorch для Apple Silicon
pip install torch==2.1.0 torchaudio==2.1.0 torchvision==0.16.0

# Telegram бот
pip install aiogram==3.3.0

# База данных
pip install sqlalchemy==2.0.23 alembic==1.12.1

# Аудио обработка
pip install pydub soundfile librosa

# CosyVoice зависимости
pip install numpy scipy sentencepiece transformers protobuf onnxruntime
pip install hydra-core omegaconf webrtcvad inflect cn2an pypinyin jieba g2p-en
```

### Вариант 2: Обновить Python до 3.10+

Если хотите использовать последние версии:

```bash
# Установка Python 3.11 через Homebrew
brew install python@3.11

# Создание нового venv с Python 3.11
python3.11 -m venv venv311
source venv311/bin/activate

# Теперь можно использовать оригинальные версии пакетов
```

## Проверка установки

После установки проверьте:

```bash
python check_system.py
```

## MPS Support

PyTorch 2.1.0 полностью поддерживает MPS (Apple Silicon GPU), так что всё будет работать быстро на вашем M-чипе!

```python
import torch
print(f"MPS доступен: {torch.backends.mps.is_available()}")
```

Должно вывести: `MPS доступен: True`

## Следующие шаги

1. ✅ Установите зависимости (команды выше)
2. Клонируйте CosyVoice: 
   ```bash
   mkdir -p third_party
   git clone https://github.com/FunAudioLLM/CosyVoice.git third_party/CosyVoice
   cd third_party/CosyVoice
   pip install -e .
   cd ../..
   ```
3. Скачайте модель: `python download_model.py`
4. Добавьте токен бота в `.env`
5. Запустите: `python run.py`
