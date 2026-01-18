#!/usr/bin/env python3
"""Тест русского языка"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели CosyVoice 3...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])
print(f"📂 Образец: {voice_sample}")

# Генерация на русском
print("\n🎯 Генерация на русском языке...")
success, error, time = cloner.generate_speech(
    text="Привет! Это тестовое сообщение на русском языке. Модель должна говорить по-русски.",
    reference_audio_path=voice_sample,
    output_path="test_russian.wav",
    prompt_text=None  # Используется prompt с инструкцией для русского
)

if success:
    audio, sr = torchaudio.load("test_russian.wav")
    rms = torch.sqrt(torch.mean(audio ** 2))
    print(f"\n✅ ГОТОВО!")
    print(f"   Файл: test_russian.wav")
    print(f"   Время: {time:.1f} сек")
    print(f"   RMS: {rms:.6f}")
    print(f"   Длительность: {audio.shape[1] / sr:.2f} сек")
    print("\n🎧 Прослушайте файл и проверьте, что язык - русский!")
    print("   open test_russian.wav")
else:
    print(f"❌ Ошибка: {error}")
