"""
Тест импортов для проверки установленных пакетов
"""
import sys

print(f"Python: {sys.version}")
print(f"Python путь: {sys.executable}")
print()

packages_to_test = [
    ("aiogram", "aiogram"),
    ("torch", "torch"),
    ("numpy", "numpy"),
    ("soundfile", "soundfile"),
    ("librosa", "librosa"),
    ("pydub", "pydub"),
    ("sqlalchemy", "sqlalchemy"),
]

print("Проверка установленных пакетов:\n")

for display_name, import_name in packages_to_test:
    try:
        module = __import__(import_name)
        version = getattr(module, "__version__", "unknown")
        print(f"✅ {display_name:15s} {version}")
    except ImportError as e:
        print(f"❌ {display_name:15s} НЕ УСТАНОВЛЕН")

print()

# Специальная проверка aiogram
try:
    import aiogram
    print(f"aiogram версия: {aiogram.__version__}")
    
    # Проверяем доступные модули
    try:
        from aiogram.enums import ParseMode
        print("  ✅ aiogram.enums.ParseMode доступен")
    except ImportError:
        print("  ❌ aiogram.enums.ParseMode недоступен (старая версия)")
    
    try:
        from aiogram.client.default import DefaultBotProperties
        print("  ✅ aiogram.client.default доступен")
    except ImportError:
        print("  ❌ aiogram.client.default недоступен (старая версия)")
        
except ImportError:
    print("❌ aiogram не установлен")

print()
print("Проверка MPS (Apple Silicon GPU):")
try:
    import torch
    if torch.backends.mps.is_available():
        print("✅ MPS доступен!")
    else:
        print("⚠️  MPS недоступен, будет использоваться CPU")
except Exception as e:
    print(f"❌ Ошибка проверки MPS: {e}")
