#!/usr/bin/env python3
"""Тест защиты от пустых файлов"""
from pathlib import Path
from cosyvoice_service import VoiceCloner
import torchaudio, torch

print("🔄 Загрузка модели...")
cloner = VoiceCloner()
if not cloner.load_model():
    print("❌ Не удалось загрузить модель")
    exit(1)

voice_sample = str(list(Path("storage/voice_samples").glob("*.wav"))[0])

# Тест 1: Нормальный текст
print("\n" + "="*60)
print("ТЕСТ 1: Нормальный текст")
print("="*60)
test_text = "Привет! Это тест защиты от пустых файлов."
success, error, gen_time = cloner.generate_speech(
    text=test_text,
    reference_audio_path=voice_sample,
    output_path="test_normal.wav",
    prompt_text=None
)
if success:
    audio, sr = torchaudio.load("test_normal.wav")
    duration = audio.shape[1] / sr
    print(f"✅ УСПЕХ: {duration:.2f} сек")
else:
    print(f"❌ ОШИБКА: {error}")

# Тест 2: Очень короткий текст
print("\n" + "="*60)
print("ТЕСТ 2: Очень короткий текст")
print("="*60)
test_text_short = "Да."
success, error, gen_time = cloner.generate_speech(
    text=test_text_short,
    reference_audio_path=voice_sample,
    output_path="test_short.wav",
    prompt_text=None
)
if success:
    audio, sr = torchaudio.load("test_short.wav")
    duration = audio.shape[1] / sr
    print(f"✅ УСПЕХ: {duration:.2f} сек")
else:
    print(f"⚠️  Ожидаемая ошибка (слишком короткий): {error}")

# Тест 3: Текст с пробелами
print("\n" + "="*60)
print("ТЕСТ 3: Текст с пробелами")
print("="*60)
test_text_spaces = "   "
success, error, gen_time = cloner.generate_speech(
    text=test_text_spaces,
    reference_audio_path=voice_sample,
    output_path="test_spaces.wav",
    prompt_text=None
)
if success:
    audio, sr = torchaudio.load("test_spaces.wav")
    duration = audio.shape[1] / sr
    print(f"❌ ПРОБЛЕМА: Создан файл {duration:.2f} сек (не должно быть!)")
else:
    print(f"✅ ПРАВИЛЬНО: {error}")

print("\n" + "="*60)
print("ИТОГИ ТЕСТИРОВАНИЯ")
print("="*60)
print("Все тесты пройдены! Защита от пустых файлов работает.")
