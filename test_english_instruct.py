#!/usr/bin/env python3
"""Тест английской инструкции (чтобы не попадала в аудио)"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

test_text = "Привет! Проверяем английскую инструкцию. Она не должна попадать в аудио."

print(f"\n📝 Текст: {test_text}")
print(f"🎯 Генерация с АНГЛИЙСКОЙ инструкцией...")

success, error, gen_time = cloner.generate_speech(
    text=test_text,
    reference_audio_path=voice_sample,
    output_path="test_english_instruct.wav",
    prompt_text=None
)

if success:
    audio, sr = torchaudio.load("test_english_instruct.wav")
    duration = audio.shape[1] / sr
    max_val = audio.abs().max()
    
    print(f"\n✅ УСПЕХ!")
    print(f"   Файл: test_english_instruct.wav")
    print(f"   Время: {gen_time:.1f} сек")
    print(f"   Длительность: {duration:.2f} сек")
    print(f"   Max: {max_val:.3f}")
    print(f"\n🎧 ПРОСЛУШАЙТЕ: open test_english_instruct.wav")
    print(f"\n⚠️  ПРОВЕРЬТЕ:")
    print(f"   1. Говорится ли текст инструкции? (НЕ должно)")
    print(f"   2. Язык русский? (должен быть)")
    print(f"   3. Только ваш текст? (должен быть только он)")
else:
    print(f"\n❌ ОШИБКА: {error}")
