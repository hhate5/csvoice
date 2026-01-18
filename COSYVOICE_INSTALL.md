# 🎯 Установка CosyVoice без pip install

## Проблема

CosyVoice не имеет `setup.py` или `pyproject.toml`, поэтому `pip install -e .` не работает.

## ✅ Решение (что уже сделано)

### 1. Репозиторий склонирован
```bash
✅ /Users/egorhh/csvoice/third_party/CosyVoice/
```

### 2. Submodules инициализированы
```bash
✅ Matcha-TTS загружен
```

### 3. Код настроен для работы без установки

В файле `cosyvoice_service/voice_cloner.py` уже добавлен код, который автоматически добавляет путь к CosyVoice:

```python
# Добавляем путь к CosyVoice в sys.path
cosyvoice_path = Path(__file__).parent.parent / "third_party" / "CosyVoice"
sys.path.insert(0, str(cosyvoice_path))

# Импортируем CosyVoice
from cosyvoice.cli.cosyvoice import CosyVoice
```

Это означает, что CosyVoice будет работать **без установки через pip**!

## 🚀 Что нужно сделать дальше

### Вариант 1: Быстрая установка (рекомендуется)

Установите только необходимые дополнительные зависимости:

```bash
cd /Users/egorhh/csvoice
source venv/bin/activate

# Установка дополнительных зависимостей для CosyVoice
./install_cosyvoice_deps.sh
```

### Вариант 2: Ручная установка

Если скрипт не работает, установите вручную:

```bash
source venv/bin/activate

# Основные зависимости для CosyVoice
pip install conformer==0.3.2
pip install HyperPyYAML==1.2.2
pip install pyworld==0.3.4
pip install gdown==5.1.0
pip install wget==3.2

# Опционально (может не установиться на Python 3.9, но не критично):
pip install modelscope==1.18.0
pip install wetext==0.0.4
```

### Вариант 3: Минимальная установка (если есть проблемы)

Если даже эти пакеты не устанавливаются, не страшно! Основные зависимости уже установлены в `requirements.txt` проекта:

- ✅ torch
- ✅ torchaudio  
- ✅ transformers
- ✅ onnxruntime
- ✅ protobuf
- ✅ hydra-core
- ✅ omegaconf

Этого может быть достаточно для базовой работы.

## 📥 Скачивание модели

После установки зависимостей:

```bash
python download_model.py
```

Или вручную:

```bash
pip install modelscope
python -c "from modelscope import snapshot_download; snapshot_download('iic/CosyVoice-300M', local_dir='./models/CosyVoice3-0.5B')"
```

## 🧪 Проверка установки

```bash
python check_system.py
```

## 🎯 Запуск бота

```bash
# 1. Убедитесь что токен бота добавлен в .env
nano .env

# 2. Запустите бота
python run.py
```

## ❓ FAQ

### Q: Почему не используем pip install -e ?
**A:** CosyVoice не предназначен для установки через pip. Он работает как standalone пакет, который мы импортируем напрямую через sys.path.

### Q: Нужны ли все зависимости из requirements.txt CosyVoice?
**A:** Нет. Многие зависимости (deepspeed, tensorrt, gradio) нужны только для обучения или веб-интерфейса. Для inference нужен минимальный набор.

### Q: Что делать если modelscope не устанавливается?
**A:** Это не критично. modelscope нужен только для скачивания модели. Если не устанавливается, скачайте модель вручную с Hugging Face или ModelScope сайта.

### Q: Работает ли это на Python 3.9?
**A:** Да! Мы адаптировали все зависимости для Python 3.9.

## 📊 Структура после установки

```
csvoice/
├── third_party/
│   └── CosyVoice/           ✅ Склонировано
│       ├── cosyvoice/       ✅ Основной код
│       ├── third_party/     
│       │   └── Matcha-TTS/  ✅ Submodule
│       └── requirements.txt
├── models/
│   └── CosyVoice3-0.5B/     ⏳ Нужно скачать
├── venv/                     ✅ С зависимостями
└── .env                      ⏳ Добавить токен
```

## ✅ Checklist

- [x] Python 3.9 установлен
- [x] venv создан
- [x] requirements.txt установлен
- [x] CosyVoice склонирован
- [x] Submodules инициализированы
- [ ] Дополнительные зависимости CosyVoice (запустите ./install_cosyvoice_deps.sh)
- [ ] Модель скачана (запустите python download_model.py)
- [ ] Токен бота добавлен в .env
- [ ] Бот запущен (python run.py)

## 🎉 Готово!

После выполнения всех шагов бот будет работать без установки CosyVoice через pip!
