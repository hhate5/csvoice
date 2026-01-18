#!/usr/bin/env python3
"""Тест настроек громкости"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

test_text = "Привет! Это тест громкости. Проверяем усиление звука."

print(f"\n📝 Текст: {test_text}")
print(f"🎯 Генерация с усилением громкости...")

success, error, gen_time = cloner.generate_speech(
    text=test_text,
    reference_audio_path=voice_sample,
    output_path="test_volume.wav",
    prompt_text=None
)

if success:
    audio, sr = torchaudio.load("test_volume.wav")
    rms = torch.sqrt(torch.mean(audio ** 2))
    max_val = audio.abs().max()
    duration = audio.shape[1] / sr
    
    print(f"\n✅ УСПЕХ!")
    print(f"   Файл: test_volume.wav")
    print(f"   Время генерации: {gen_time:.1f} сек")
    print(f"   Длительность: {duration:.2f} сек")
    print(f"   Max амплитуда: {max_val:.3f}")
    print(f"   RMS: {rms:.6f}")
    print(f"\n🎧 Прослушайте: open test_volume.wav")
    
    if max_val > 0.8:
        print(f"   ✅ Громкость оптимальная!")
    elif max_val > 0.5:
        print(f"   ⚠️  Громкость средняя, можно увеличить AUDIO_VOLUME_BOOST")
    else:
        print(f"   ❌ Громкость низкая! Увеличьте AUDIO_VOLUME_BOOST до 1.5")
else:
    print(f"\n❌ Ошибка: {error}")
