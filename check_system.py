"""
Скрипт проверки системных требований
"""
import sys
import platform
import subprocess
from pathlib import Path


def check_python():
    """Проверка версии Python"""
    version = sys.version_info
    print(f"🐍 Python: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print("   ❌ Требуется Python 3.10 или выше")
        return False
    else:
        print("   ✅ Версия подходит")
        return True


def check_os():
    """Проверка операционной системы"""
    os_name = platform.system()
    print(f"💻 ОС: {os_name} {platform.release()}")
    
    if os_name == "Darwin":
        # macOS
        machine = platform.machine()
        print(f"   Архитектура: {machine}")
        
        if machine == "arm64":
            print("   ✅ Apple Silicon (M1/M2/M3/M4)")
            print("   ✅ MPS ускорение доступно")
        elif machine == "x86_64":
            print("   ⚠️  Intel процессор - будет использоваться CPU")
            print("   (генерация будет медленнее)")
        
        return True
    else:
        print("   ⚠️  Не macOS - могут быть проблемы с настройкой")
        return True


def check_memory():
    """Проверка доступной памяти"""
    try:
        if platform.system() == "Darwin":
            result = subprocess.run(
                ["sysctl", "hw.memsize"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                mem_bytes = int(result.stdout.split(":")[1].strip())
                mem_gb = mem_bytes / (1024**3)
                print(f"💾 Память: {mem_gb:.1f} GB")
                
                if mem_gb >= 16:
                    print("   ✅ Достаточно памяти")
                    return True
                elif mem_gb >= 8:
                    print("   ⚠️  8+ GB - может работать, но будет медленно")
                    return True
                else:
                    print("   ❌ Недостаточно памяти (нужно минимум 8 GB)")
                    return False
    except Exception as e:
        print(f"   ⚠️  Не удалось проверить память: {e}")
    
    return True


def check_disk_space():
    """Проверка свободного места на диске"""
    try:
        import shutil
        total, used, free = shutil.disk_usage(".")
        free_gb = free / (1024**3)
        print(f"💿 Свободное место: {free_gb:.1f} GB")
        
        if free_gb >= 20:
            print("   ✅ Достаточно места")
            return True
        else:
            print("   ⚠️  Мало места (рекомендуется 20+ GB)")
            return False
    except Exception as e:
        print(f"   ⚠️  Не удалось проверить: {e}")
        return True


def check_ffmpeg():
    """Проверка установки FFmpeg"""
    try:
        result = subprocess.run(
            ["ffmpeg", "-version"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            version_line = result.stdout.split("\n")[0]
            print(f"🎵 FFmpeg: {version_line}")
            print("   ✅ Установлен")
            return True
        else:
            print("🎵 FFmpeg: не установлен")
            print("   ❌ Установите: brew install ffmpeg")
            return False
    except FileNotFoundError:
        print("🎵 FFmpeg: не найден")
        print("   ❌ Установите: brew install ffmpeg")
        return False


def check_git():
    """Проверка Git"""
    try:
        result = subprocess.run(
            ["git", "--version"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print(f"📦 Git: {result.stdout.strip()}")
            print("   ✅ Установлен")
            return True
        else:
            print("   ❌ Git не найден")
            return False
    except FileNotFoundError:
        print("📦 Git: не найден")
        print("   ❌ Установите Git")
        return False


def check_torch():
    """Проверка PyTorch и MPS"""
    try:
        import torch
        print(f"🔥 PyTorch: {torch.__version__}")
        print("   ✅ Установлен")
        
        if torch.backends.mps.is_available():
            print("   ✅ MPS доступен (Apple Silicon GPU)")
        elif torch.cuda.is_available():
            print("   ✅ CUDA доступен")
        else:
            print("   ⚠️  Будет использоваться CPU")
        
        return True
    except ImportError:
        print("🔥 PyTorch: не установлен")
        print("   ⚠️  Установите зависимости: pip install -r requirements.txt")
        return False


def check_project_structure():
    """Проверка структуры проекта"""
    print("\n📁 Проверка структуры проекта:")
    
    required_dirs = ["bot", "cosyvoice_service", "database", "storage", "models"]
    required_files = ["requirements.txt", "config.py", "run.py", ".env.example"]
    
    all_ok = True
    
    for dir_name in required_dirs:
        if Path(dir_name).exists():
            print(f"   ✅ {dir_name}/")
        else:
            print(f"   ❌ {dir_name}/ не найден")
            all_ok = False
    
    for file_name in required_files:
        if Path(file_name).exists():
            print(f"   ✅ {file_name}")
        else:
            print(f"   ❌ {file_name} не найден")
            all_ok = False
    
    # Проверка .env
    if Path(".env").exists():
        print("   ✅ .env (настроен)")
    else:
        print("   ⚠️  .env не найден (скопируйте из .env.example)")
    
    # Проверка модели
    model_path = Path("models/CosyVoice3-0.5B")
    if model_path.exists() and list(model_path.glob("*")):
        print("   ✅ models/CosyVoice3-0.5B/ (модель скачана)")
    else:
        print("   ⚠️  models/CosyVoice3-0.5B/ (модель не скачана)")
    
    # Проверка CosyVoice
    cosyvoice_path = Path("third_party/CosyVoice")
    if cosyvoice_path.exists():
        print("   ✅ third_party/CosyVoice/ (репозиторий склонирован)")
    else:
        print("   ⚠️  third_party/CosyVoice/ (репозиторий не найден)")
    
    return all_ok


def main():
    print("=" * 60)
    print("🔍 Проверка системных требований для CosyVoice Bot")
    print("=" * 60)
    print()
    
    checks = [
        ("Python", check_python),
        ("Операционная система", check_os),
        ("Память", check_memory),
        ("Дисковое пространство", check_disk_space),
        ("FFmpeg", check_ffmpeg),
        ("Git", check_git),
    ]
    
    results = []
    for name, check_func in checks:
        try:
            result = check_func()
            results.append(result)
        except Exception as e:
            print(f"   ❌ Ошибка проверки: {e}")
            results.append(False)
        print()
    
    # Проверка PyTorch (если установлен)
    try:
        torch_ok = check_torch()
        print()
    except:
        torch_ok = False
    
    # Проверка структуры
    structure_ok = check_project_structure()
    print()
    
    # Итоги
    print("=" * 60)
    print("📊 Итоги проверки:")
    print("=" * 60)
    
    passed = sum(results)
    total = len(results)
    
    if all(results):
        print("✅ Все базовые требования выполнены!")
    else:
        print(f"⚠️  Выполнено {passed}/{total} базовых требований")
    
    print()
    
    if not torch_ok:
        print("⚠️  PyTorch не установлен - запустите: pip install -r requirements.txt")
    
    if not structure_ok:
        print("⚠️  Некоторые файлы проекта отсутствуют")
    
    print()
    print("Следующие шаги:")
    
    if not Path(".env").exists():
        print("  1. Скопируйте .env.example в .env и настройте")
    
    if not Path("third_party/CosyVoice").exists():
        print("  2. Установите CosyVoice: ./setup.sh или следуйте README")
    
    if not Path("models/CosyVoice3-0.5B").exists() or not list(Path("models/CosyVoice3-0.5B").glob("*")):
        print("  3. Скачайте модель: python download_model.py")
    
    if all([Path(".env").exists(), Path("third_party/CosyVoice").exists(), torch_ok]):
        print("  🚀 Все готово! Запустите: python run.py")
    
    print()


if __name__ == "__main__":
    main()
