#!/usr/bin/env python3
"""Тест стабильности языка с inference_instruct2"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

# Тест стабильности языка
test_texts = [
    "Привет! Это первый тест стабильности языка.",
    "Сегодня мы проверяем, будет ли язык всегда русским.",
    "Качество должно быть стабильным на всём протяжении.",
]

for idx, test_text in enumerate(test_texts, 1):
    print(f"\n{'='*60}")
    print(f"ТЕСТ {idx}: {test_text[:30]}...")
    print('='*60)
    
    success, error, gen_time = cloner.generate_speech(
        text=test_text,
        reference_audio_path=voice_sample,
        output_path=f"test_instruct_{idx}.wav",
        prompt_text=None
    )
    
    if success:
        audio, sr = torchaudio.load(f"test_instruct_{idx}.wav")
        duration = audio.shape[1] / sr
        max_val = audio.abs().max()
        print(f"✅ УСПЕХ: {duration:.2f} сек, Max: {max_val:.3f}")
        print(f"   🎧 open test_instruct_{idx}.wav")
    else:
        print(f"❌ ОШИБКА: {error}")

print(f"\n{'='*60}")
print("ИТОГИ ТЕСТИРОВАНИЯ")
print('='*60)
print("Прослушайте все 3 файла и проверьте:")
print("1. Все ли на русском языке? ✅")
print("2. Нет ли переключений языка? ✅")
print("3. Стабильное ли качество? ✅")
