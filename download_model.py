"""
Скрипт для скачивания модели CosyVoice3
"""
import sys
from pathlib import Path


def download_via_modelscope():
    """Скачивание через ModelScope"""
    try:
        from modelscope import snapshot_download
        print("📥 Скачивание модели через ModelScope...")
        print("   Это может занять 10-20 минут в зависимости от скорости интернета")
        
        model_dir = snapshot_download(
            'iic/CosyVoice-300M',
            local_dir='./models/CosyVoice3-0.5B'
        )
        
        print(f"✅ Модель скачана в: {model_dir}")
        return True
    except ImportError:
        print("❌ ModelScope не установлен. Установите: pip install modelscope")
        return False
    except Exception as e:
        print(f"❌ Ошибка при скачивании: {e}")
        return False


def download_via_huggingface():
    """Скачивание через Hugging Face"""
    try:
        from huggingface_hub import snapshot_download
        print("📥 Скачивание модели через Hugging Face...")
        print("   Это может занять 10-20 минут в зависимости от скорости интернета")
        
        model_dir = snapshot_download(
            'FunAudioLLM/CosyVoice-300M',
            local_dir='./models/CosyVoice3-0.5B'
        )
        
        print(f"✅ Модель скачана в: {model_dir}")
        return True
    except ImportError:
        print("❌ huggingface-hub не установлен. Установите: pip install huggingface-hub")
        return False
    except Exception as e:
        print(f"❌ Ошибка при скачивании: {e}")
        return False


def main():
    print("🎯 Скрипт загрузки модели CosyVoice3-0.5B")
    print("=" * 50)
    
    # Проверяем, не установлена ли уже модель
    model_path = Path("./models/CosyVoice3-0.5B")
    if model_path.exists() and list(model_path.glob("*")):
        print(f"⚠️  Модель уже существует в {model_path}")
        response = input("Перезаписать? (y/n): ")
        if response.lower() != 'y':
            print("Отменено")
            return
    
    print("\nВыберите источник загрузки:")
    print("1. ModelScope (рекомендуется для Китая)")
    print("2. Hugging Face (рекомендуется для остального мира)")
    
    choice = input("\nВведите номер (1 или 2): ").strip()
    
    if choice == "1":
        success = download_via_modelscope()
    elif choice == "2":
        success = download_via_huggingface()
    else:
        print("❌ Неверный выбор")
        return
    
    if success:
        print("\n" + "=" * 50)
        print("✅ Модель успешно скачана!")
        print("\nСледующие шаги:")
        print("1. Убедитесь, что .env файл настроен (токен бота)")
        print("2. Запустите бота: python run.py")
    else:
        print("\n❌ Не удалось скачать модель")
        print("\nПопробуйте альтернативный способ или скачайте вручную:")
        print("https://www.modelscope.cn/models/iic/CosyVoice-300M")
        print("https://huggingface.co/FunAudioLLM/CosyVoice-300M")


if __name__ == "__main__":
    main()
