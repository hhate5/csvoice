#!/usr/bin/env python3
"""Тест после исправления"""
from pathlib import Path
from cosyvoice_service import VoiceCloner

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

print("\n🎯 Тест генерации...")
success, error, gen_time = cloner.generate_speech(
    text="Привет! Это тестовое сообщение после исправления ошибки.",
    reference_audio_path=voice_sample,
    output_path="test_fixed.wav",
    prompt_text=None
)

if success:
    print(f"\n✅ УСПЕХ!")
    print(f"   Файл: test_fixed.wav")
    print(f"   Время: {gen_time:.1f} сек")
    print("\n🎧 Прослушайте: open test_fixed.wav")
else:
    print(f"\n❌ Ошибка: {error}")
