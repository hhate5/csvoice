# 🎯 Настройки инструкций (INSTRUCT2)

## 📊 Параметр `INSTRUCT_TEXT`

### Что это?
`INSTRUCT_TEXT` - это **текстовая инструкция** для модели CosyVoice3, которая **жестко фиксирует** язык и стиль речи.

### Формат:
```
You are a helpful assistant. [ИНСТРУКЦИЯ НА ЛЮБОМ ЯЗЫКЕ]<|endofprompt|>
```

**Важно:** 
- Префикс `You are a helpful assistant.` обязателен
- Суффикс `<|endofprompt|>` обязателен
- Между ними - ваша инструкция

---

## 🎛️ Примеры инструкций

### Русский язык (по умолчанию)
```env
INSTRUCT_TEXT="You are a helpful assistant. Говори только на русском языке.<|endofprompt|>"
```
✅ Всегда русский язык

### Английский язык
```env
INSTRUCT_TEXT="You are a helpful assistant. Speak in English only.<|endofprompt|>"
```
✅ Всегда английский

### Китайский язык
```env
INSTRUCT_TEXT="You are a helpful assistant. 请用中文说话。<|endofprompt|>"
```
✅ Всегда китайский

### Диалекты (китайские)
```env
# Кантонский (广东话)
INSTRUCT_TEXT="You are a helpful assistant. 请用广东话表达。<|endofprompt|>"

# Северо-восточный диалект (东北话)
INSTRUCT_TEXT="You are a helpful assistant. 请用东北话表达。<|endofprompt|>"

# Сычуаньский (四川话)
INSTRUCT_TEXT="You are a helpful assistant. 请用四川话表达。<|endofprompt|>"
```

---

## 🎨 Контроль стиля

### Скорость речи
```env
# Медленная речь
INSTRUCT_TEXT="You are a helpful assistant. Говори медленно и четко.<|endofprompt|>"

# Быстрая речь (китайский)
INSTRUCT_TEXT="You are a helpful assistant. 请用尽可能快地语速说一句话。<|endofprompt|>"
```

### Громкость
```env
# Громкая речь (английский)
INSTRUCT_TEXT="You are a helpful assistant. Please say a sentence as loudly as possible.<|endofprompt|>"

# Тихая речь (английский)
INSTRUCT_TEXT="You are a helpful assistant. Please say a sentence in a very soft voice.<|endofprompt|>"
```

### Эмоции
```env
# Радостная речь (китайский)
INSTRUCT_TEXT="You are a helpful assistant. 请非常开心地说一句话。<|endofprompt|>"

# Грустная речь (китайский)
INSTRUCT_TEXT="You are a helpful assistant. 请非常伤心地说一句话。<|endofprompt|>"
```

---

## 🔧 Технические детали

### Почему `inference_instruct2`?

**До v1.1.5 использовали:**
```python
inference_cross_lingual(tts_text="<|ru|>Текст", ...)  # ❌ Нестабильно!
```

**Теперь используем (v1.1.5+):**
```python
inference_instruct2(
    tts_text="Текст",  # БЕЗ префиксов!
    instruct_text="You are a helpful assistant. Говори только на русском языке.<|endofprompt|>",
    ...
)  # ✅ Стабильно!
```

### Преимущества `instruct2`:
1. **Официальный метод** CosyVoice3 для контроля
2. **Текстовая инструкция** понятнее модели, чем токены
3. **Жесткая фиксация** языка на всем протяжении
4. **Нет переключений** языка в середине генерации
5. **Поддержка стилей** (громкость, скорость, эмоции)

---

## 📚 Полный список поддерживаемых инструкций

### Диалекты (из official examples):
```
广东话 (Кантонский)
东北话 (Северо-восточный)
甘肃话 (Ганьсу)
贵州话 (Гуйчжоу)
河南话 (Хэнань)
湖北话 (Хубэй)
湖南话 (Хунань)
江西话 (Цзянси)
闽南话 (Миньнань)
宁夏话 (Нинся)
山西话 (Шаньси)
陕西话 (Шэньси)
山东话 (Шаньдун)
上海话 (Шанхай)
四川话 (Сычуань)
天津话 (Тяньцзинь)
云南话 (Юньнань)
```

### Стили (из official examples):
```
as loudly as possible (очень громко)
in a very soft voice (очень тихо)
用尽可能慢地语速 (очень медленно)
用尽可能快地语速 (очень быстро)
非常开心地 (очень радостно)
非常伤心地 (очень грустно)
非常愤怒地 (очень сердито)
非常惊讶地 (очень удивленно)
非常害怕地 (очень испуганно)
非常冷静地 (очень спокойно)
```

---

## 💡 Советы

### 1. Для стабильного русского
```env
INSTRUCT_TEXT="You are a helpful assistant. Говори только на русском языке.<|endofprompt|>"
```
Или более строго:
```env
INSTRUCT_TEXT="You are a helpful assistant. Говори исключительно на русском языке, не переключайся на другие языки.<|endofprompt|>"
```

### 2. Для многоязычных текстов
Если в одном тексте нужны разные языки - разбейте на части и генерируйте отдельно с разными `INSTRUCT_TEXT`.

### 3. Комбинирование стилей
```env
INSTRUCT_TEXT="You are a helpful assistant. Говори на русском языке медленно и громко.<|endofprompt|>"
```

### 4. Тестирование
Всегда тестируйте новую инструкцию на коротком тексте перед использованием.

---

## 🔄 Применение изменений

После изменения `.env`:

```bash
cd /Users/egorhh/csvoice
source venv/bin/activate
python run.py
```

Изменения применятся сразу! ✨

---

## 📊 Сравнение методов

| Метод | Стабильность | Гибкость | Рекомендуется |
|-------|--------------|----------|---------------|
| `cross_lingual` + токены `<\|ru\|>` | ⭐⭐ | ⭐⭐⭐ | ❌ v1.1.3 |
| **`instruct2` + INSTRUCT_TEXT** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ✅ v1.1.5+ |

---

## 🎯 Решение проблем

### Проблема: Язык все равно переключается
**Решение:** Сделайте инструкцию более строгой:
```env
INSTRUCT_TEXT="You are a helpful assistant. Говори ИСКЛЮЧИТЕЛЬНО на русском языке. Никогда не переключайся на английский или другие языки.<|endofprompt|>"
```

### Проблема: Хочу другой язык
**Решение:** Измените инструкцию на нужный язык:
```env
# Английский:
INSTRUCT_TEXT="You are a helpful assistant. Speak ONLY in English.<|endofprompt|>"

# Китайский:
INSTRUCT_TEXT="You are a helpful assistant. 只用中文说话。<|endofprompt|>"
```

---

## 📚 См. также

- `LANGUAGE_SETTINGS.md` - Информация о языках (старый метод)
- `QUALITY_SETTINGS.md` - Настройки качества
- `CHANGELOG.md` - История изменений (v1.1.5)

---

**Метод `instruct2` - это правильный и стабильный способ контроля языка в CosyVoice3!** ✨
