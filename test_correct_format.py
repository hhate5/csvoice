#!/usr/bin/env python3
"""Тест с правильным форматом prompt"""
import sys
sys.path.insert(0, 'third_party/CosyVoice')
sys.path.insert(0, 'third_party/CosyVoice/third_party/Matcha-TTS')

from cosyvoice.cli.cosyvoice import AutoModel
import torchaudio

model_path = "models/FunAudioLLM/Fun-CosyVoice3-0___5B-2512"
voice_sample = "storage/voice_samples/user_166334358_1768664737.wav"

# ВАЖНО: Используем более длинный текст для генерации
test_text = "Здравствуйте! Меня зовут Егор, и я тестирую систему клонирования голоса. Сегодня прекрасная погода, и я надеюсь что эта технология работает корректно."

print(f"🔄 Загрузка модели...")
cosyvoice = AutoModel(model_dir=model_path)

# ПРАВИЛЬНЫЙ формат: в prompt_text идет ТОЛЬКО инструкция + короткое описание
# Сам генерируемый текст НЕ включается в prompt_text
print("\n=== ПРАВИЛЬНЫЙ ФОРМАТ ===")
try:
    output = []
    for i, j in enumerate(cosyvoice.inference_zero_shot(
        tts_text=test_text,  # Текст для генерации
        prompt_text="You are a helpful assistant.<|endofprompt|>Это образец голоса для клонирования.",  # Описание референса
        prompt_wav=voice_sample,
        stream=False
    )):
        output.append(j['tts_speech'])
    
    if output:
        audio = output[0]
        torchaudio.save("correct_format.wav", audio.cpu(), cosyvoice.sample_rate)
        print("✅ Сохранено: correct_format.wav")
        print(f"   Длительность: {audio.shape[1] / cosyvoice.sample_rate:.2f} сек")
except Exception as e:
    print(f"❌ Ошибка: {e}")
    import traceback
    traceback.print_exc()

print("\n🎧 Прослушайте: correct_format.wav")
print("   Этот вариант должен правильно озвучить ваш текст!")
