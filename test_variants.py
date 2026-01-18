#!/usr/bin/env python3
"""Тест разных вариантов генерации для русского"""
import sys
sys.path.insert(0, 'third_party/CosyVoice')
sys.path.insert(0, 'third_party/CosyVoice/third_party/Matcha-TTS')

from cosyvoice.cli.cosyvoice import AutoModel
import torchaudio

model_path = "models/FunAudioLLM/Fun-CosyVoice3-0___5B-2512"
voice_sample = "storage/voice_samples/user_166334358_1768664737.wav"
test_text = "Привет! Меня зовут Егор."

print(f"🔄 Загрузка модели из {model_path}...")
cosyvoice = AutoModel(model_dir=model_path)
print(f"✅ Модель загружена: {cosyvoice.__class__.__name__}")
print(f"   Sample rate: {cosyvoice.sample_rate}")

# Вариант 1: Базовый zero-shot с русской инструкцией
print("\n=== ВАРИАНТ 1: Zero-shot с русской инструкцией ===")
try:
    output = []
    for i, j in enumerate(cosyvoice.inference_zero_shot(
        tts_text=test_text,
        prompt_text="You are a helpful assistant. Please speak in Russian language.<|endofprompt|>" + test_text,
        prompt_wav=voice_sample,
        stream=False
    )):
        output.append(j['tts_speech'])
    
    if output:
        audio = output[0]
        torchaudio.save("variant1.wav", audio.cpu(), cosyvoice.sample_rate)
        print("✅ Сохранено: variant1.wav")
except Exception as e:
    print(f"❌ Ошибка: {e}")

# Вариант 2: Zero-shot без инструкции (базовый)
print("\n=== ВАРИАНТ 2: Zero-shot БЕЗ инструкции ===")
try:
    output = []
    for i, j in enumerate(cosyvoice.inference_zero_shot(
        tts_text=test_text,
        prompt_text="You are a helpful assistant.<|endofprompt|>" + test_text,
        prompt_wav=voice_sample,
        stream=False
    )):
        output.append(j['tts_speech'])
    
    if output:
        audio = output[0]
        torchaudio.save("variant2.wav", audio.cpu(), cosyvoice.sample_rate)
        print("✅ Сохранено: variant2.wav")
except Exception as e:
    print(f"❌ Ошибка: {e}")

# Вариант 3: Cross-lingual (для мультиязычности)
print("\n=== ВАРИАНТ 3: Cross-lingual ===")
try:
    output = []
    for i, j in enumerate(cosyvoice.inference_cross_lingual(
        tts_text="You are a helpful assistant.<|endofprompt|>" + test_text,
        prompt_wav=voice_sample,
        stream=False
    )):
        output.append(j['tts_speech'])
    
    if output:
        audio = output[0]
        torchaudio.save("variant3.wav", audio.cpu(), cosyvoice.sample_rate)
        print("✅ Сохранено: variant3.wav")
except Exception as e:
    print(f"❌ Ошибка: {e}")

# Вариант 4: С английским переводом в prompt
print("\n=== ВАРИАНТ 4: С переводом в prompt ===")
try:
    output = []
    for i, j in enumerate(cosyvoice.inference_zero_shot(
        tts_text=test_text,
        prompt_text="You are a helpful assistant. Say this in Russian: Hello! My name is Egor.<|endofprompt|>" + test_text,
        prompt_wav=voice_sample,
        stream=False
    )):
        output.append(j['tts_speech'])
    
    if output:
        audio = output[0]
        torchaudio.save("variant4.wav", audio.cpu(), cosyvoice.sample_rate)
        print("✅ Сохранено: variant4.wav")
except Exception as e:
    print(f"❌ Ошибка: {e}")

print("\n" + "="*60)
print("📁 Созданы файлы: variant1.wav, variant2.wav, variant3.wav, variant4.wav")
print("🎧 Прослушайте каждый и определите, какой вариант работает лучше!")
print("="*60)
