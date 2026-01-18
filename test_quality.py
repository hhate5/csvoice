#!/usr/bin/env python3
"""Тест улучшенного качества на длинных текстах"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

# Длинный текст для проверки качества
long_text = """
Привет! Это тестовое сообщение для проверки качества генерации на длинных текстах.
Сегодня я хочу рассказать вам о том, как работает система клонирования голоса.
Это удивительная технология, которая позволяет создавать реалистичную речь.
Качество должно быть стабильным на протяжении всего текста.
"""

print(f"\n📝 Длина текста: {len(long_text)} символов")
print(f"🎯 Генерация с улучшенным качеством...")

success, error, gen_time = cloner.generate_speech(
    text=long_text.strip(),
    reference_audio_path=voice_sample,
    output_path="test_quality.wav",
    prompt_text=None
)

if success:
    audio, sr = torchaudio.load("test_quality.wav")
    rms = torch.sqrt(torch.mean(audio ** 2))
    duration = audio.shape[1] / sr
    
    print(f"\n✅ УСПЕХ!")
    print(f"   Файл: test_quality.wav")
    print(f"   Время генерации: {gen_time:.1f} сек")
    print(f"   Длительность аудио: {duration:.2f} сек")
    print(f"   RMS: {rms:.6f}")
    print(f"\n🎧 Прослушайте: open test_quality.wav")
    print(f"   Качество должно быть стабильным на всём протяжении!")
else:
    print(f"\n❌ Ошибка: {error}")
