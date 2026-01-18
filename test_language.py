#!/usr/bin/env python3
"""Тест языковых настроек"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

# Тест на русском языке
test_text_ru = "Привет! Это тест языковых настроек. Теперь язык всегда должен быть русским."

print(f"\n📝 Текст: {test_text_ru}")
print(f"🎯 Генерация с языковым токеном...")

success, error, gen_time = cloner.generate_speech(
    text=test_text_ru,
    reference_audio_path=voice_sample,
    output_path="test_language.wav",
    prompt_text=None
)

if success:
    audio, sr = torchaudio.load("test_language.wav")
    rms = torch.sqrt(torch.mean(audio ** 2))
    max_val = audio.abs().max()
    duration = audio.shape[1] / sr
    
    print(f"\n✅ УСПЕХ!")
    print(f"   Файл: test_language.wav")
    print(f"   Время генерации: {gen_time:.1f} сек")
    print(f"   Длительность: {duration:.2f} сек")
    print(f"   Max амплитуда: {max_val:.3f}")
    print(f"   RMS: {rms:.6f}")
    print(f"\n🎧 Прослушайте: open test_language.wav")
    print(f"   🌐 ПРОВЕРЬТЕ: Язык должен быть РУССКИМ!")
else:
    print(f"\n❌ Ошибка: {error}")
