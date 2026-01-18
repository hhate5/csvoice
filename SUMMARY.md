# 📋 Итоговая инструкция по установке

## 🎯 Полный список команд для запуска бота

### 1. Установите недостающие зависимости

```bash
cd /Users/egorhh/csvoice
source venv/bin/activate

# Установите ВСЕ зависимости одной командой:
pip install \
    openai-whisper==20231117 \
    conformer==0.3.2 \
    modelscope==1.18.0 \
    diffusers==0.29.0 \
    lightning==2.2.4 \
    rich==13.7.1
```

### 2. Перезапустите бота

```bash
python run.py
```

## ✅ Что уже установлено

- ✅ Python 3.9
- ✅ FFmpeg
- ✅ venv с базовыми зависимостями
- ✅ PyTorch 2.1.0 с MPS
- ✅ transformers 4.44.2 (с Qwen2)
- ✅ ruamel.yaml 0.18.6
- ✅ aiogram 3.3.0
- ✅ CosyVoice репозиторий
- ✅ Matcha-TTS submodule

## ⏳ Что нужно установить СЕЙЧАС

Выполните команду выше для установки:
- openai-whisper
- conformer  
- modelscope
- diffusers
- lightning
- rich

## 🔮 Что будет дальше

После установки всех зависимостей получите ошибку:
```
❌ Модель не найдена в ./models/CosyVoice3-0.5B
```

Это **нормально**! Значит все зависимости установлены, осталось только скачать модель.

## 📥 Как скачать модель

```bash
python download_model.py
```

Или вручную:
```bash
pip install modelscope
python -c "from modelscope import snapshot_download; snapshot_download('iic/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')"
```

## 🚀 После скачивания модели

```bash
python run.py
```

Бот полностью заработает! 🎉

## 📋 Краткая шпаргалка

```bash
# 1. Установить зависимости
pip install openai-whisper==20231117 conformer==0.3.2 modelscope==1.18.0 diffusers==0.29.0 lightning==2.2.4 rich==13.7.1

# 2. Попробовать запустить
python run.py

# 3. Скачать модель (когда попросит)
python download_model.py

# 4. Запустить снова
python run.py
```

---

**Мы почти у цели!** Осталось всего 2 шага! 🎯
