#!/usr/bin/env python3
"""Финальный тест бота с русским языком"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

# Тест с разными текстами
test_texts = [
    "Привет! Это тестовое сообщение.",
    "Сегодня отличная погода для прогулки.",
    "Я проверяю качество синтеза речи на русском языке."
]

for idx, text in enumerate(test_texts, 1):
    print(f"\n{'='*60}")
    print(f"ТЕСТ {idx}: {text}")
    print('='*60)
    
    output_file = f"final_test_{idx}.wav"
    success, error, gen_time = cloner.generate_speech(
        text=text,
        reference_audio_path=voice_sample,
        output_path=output_file,
        prompt_text=None
    )
    
    if success:
        audio, sr = torchaudio.load(output_file)
        rms = torch.sqrt(torch.mean(audio ** 2))
        duration = audio.shape[1] / sr
        
        print(f"✅ Успешно!")
        print(f"   Файл: {output_file}")
        print(f"   Время генерации: {gen_time:.1f} сек")
        print(f"   Длительность аудио: {duration:.2f} сек")
        print(f"   RMS: {rms:.6f}")
    else:
        print(f"❌ Ошибка: {error}")

print(f"\n{'='*60}")
print("✅ ВСЕ ТЕСТЫ ЗАВЕРШЕНЫ!")
print("🎧 Прослушайте файлы:")
for i in range(1, 4):
    print(f"   - final_test_{i}.wav")
print('='*60)
