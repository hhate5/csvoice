"""
Интеграция с CosyVoice для клонирования голоса
"""
import os
import sys
import time
import uuid
import re
from pathlib import Path
from typing import Optional, Tuple, List
import torch
import torchaudio
import numpy as np
import config
from .audio_processor import AudioProcessor


class VoiceCloner:
    """
    Класс для работы с CosyVoice моделью
    """
    
    def __init__(self):
        self.device = self._get_device()
        self.model = None
        self.audio_processor = AudioProcessor()
        self.model_loaded = False
        
        print(f"🔧 VoiceCloner инициализирован с устройством: {self.device}")
    
    def _get_device(self) -> torch.device:
        """
        Определяем устройство для вычислений
        """
        if config.DEVICE == "mps" and torch.backends.mps.is_available():
            return torch.device("mps")
        elif config.DEVICE == "cuda" and torch.cuda.is_available():
            return torch.device("cuda")
        else:
            print("⚠️  MPS/CUDA недоступен, используем CPU")
            return torch.device("cpu")
    
    def split_text_by_sentences(self, text: str, max_length: int = None) -> List[str]:
        """
        Разбивает текст на предложения для лучшего качества генерации
        """
        if max_length is None:
            max_length = config.TEXT_SPLIT_LENGTH
        
        # Если текст короткий, не разбиваем
        if len(text) <= max_length:
            return [text]
        
        # Разбиваем по знакам препинания
        sentences = re.split(r'([.!?;]\s+)', text)
        
        chunks = []
        current_chunk = ""
        
        for i in range(0, len(sentences), 2):
            sentence = sentences[i]
            punctuation = sentences[i + 1] if i + 1 < len(sentences) else ""
            
            if len(current_chunk) + len(sentence) > max_length and current_chunk:
                chunks.append(current_chunk.strip())
                current_chunk = sentence + punctuation
            else:
                current_chunk += sentence + punctuation
        
        if current_chunk.strip():
            chunks.append(current_chunk.strip())
        
        return chunks if chunks else [text]
    
    def load_model(self):
        """
        Загрузка модели CosyVoice
        """
        if self.model_loaded:
            print("✅ Модель уже загружена")
            return True
        
        try:
            print("🔄 Загрузка модели CosyVoice...")
            start_time = time.time()
            
            # Добавляем путь к CosyVoice в sys.path
            cosyvoice_path = Path(__file__).parent.parent / "third_party" / "CosyVoice"
            if not cosyvoice_path.exists():
                print(f"❌ CosyVoice не найден в {cosyvoice_path}")
                print("   Пожалуйста, клонируйте репозиторий:")
                print("   git clone https://github.com/FunAudioLLM/CosyVoice.git third_party/CosyVoice")
                return False
            
            sys.path.insert(0, str(cosyvoice_path))
            
            # Добавляем путь к Matcha-TTS (нужен для импорта, но не для установки)
            matcha_path = cosyvoice_path / "third_party" / "Matcha-TTS"
            if matcha_path.exists():
                sys.path.insert(0, str(matcha_path))
                print(f"✅ Matcha-TTS добавлен в path: {matcha_path}")
            else:
                print(f"⚠️  Matcha-TTS не найден в {matcha_path}")
            
            # Импортируем AutoModel (работает с CosyVoice1/2/3)
            try:
                from cosyvoice.cli.cosyvoice import AutoModel
                use_automodel = True
            except ImportError:
                from cosyvoice.cli.cosyvoice import CosyVoice
                use_automodel = False
            
            # Загружаем модель
            model_path = config.COSYVOICE_MODEL_PATH
            if not model_path.exists():
                print(f"❌ Модель не найдена в {model_path}")
                print("   Пожалуйста, скачайте модель CosyVoice")
                return False
            
            # AutoModel автоматически определяет тип модели (v1/v2/v3)
            if use_automodel:
                self.model = AutoModel(model_dir=str(model_path))
            else:
                self.model = CosyVoice(str(model_path))
            
            # Переносим на нужное устройство
            if self.device.type == "mps":
                # Для MPS может потребоваться специальная настройка
                print("🔧 Настройка для Apple Silicon MPS...")
                # Некоторые операции могут не поддерживаться на MPS
                # В этом случае модель останется на CPU, но это нормально
            
            self.model_loaded = True
            elapsed = time.time() - start_time
            
            print(f"✅ Модель загружена за {elapsed:.1f} секунд")
            return True
            
        except Exception as e:
            print(f"❌ Ошибка загрузки модели: {e}")
            import traceback
            traceback.print_exc()
            return False
    
    def create_voice_id(self, user_id: int) -> str:
        """
        Создание уникального ID для голоса
        """
        return f"voice_{user_id}_{uuid.uuid4().hex[:8]}"
    
    def clone_voice(self, audio_path: str, voice_id: str) -> Tuple[bool, Optional[str]]:
        """
        Клонирование голоса из образца (регистрация голоса)
        
        Args:
            audio_path: путь к аудио образцу
            voice_id: уникальный ID голоса
            
        Returns:
            (success, error_message)
        """
        try:
            if not self.model_loaded:
                if not self.load_model():
                    return False, "Не удалось загрузить модель"
            
            # Проверяем существование файла
            if not Path(audio_path).exists():
                return False, f"Файл не найден: {audio_path}"
            
            # Загружаем аудио
            audio, sr = self.audio_processor.load_audio_for_model(audio_path)
            
            # В CosyVoice zero-shot режиме мы не храним отдельные embeddings
            # Вместо этого мы будем использовать сам аудио файл как референс
            # при генерации. Поэтому здесь просто валидируем, что файл корректный
            
            print(f"✅ Голос {voice_id} зарегистрирован (длительность: {len(audio)/sr:.1f}с)")
            return True, None
            
        except Exception as e:
            error_msg = f"Ошибка клонирования голоса: {str(e)}"
            print(f"❌ {error_msg}")
            import traceback
            traceback.print_exc()
            return False, error_msg
    
    def generate_speech(
        self, 
        text: str, 
        reference_audio_path: str,
        output_path: str,
        prompt_text: Optional[str] = None
    ) -> Tuple[bool, Optional[str], Optional[float]]:
        """
        Генерация речи с клонированным голосом
        
        Args:
            text: текст для синтеза
            reference_audio_path: путь к референсному аудио (образец голоса)
            output_path: куда сохранить результат
            prompt_text: текст, который произносится в референсном аудио (опционально)
            
        Returns:
            (success, error_message, generation_time)
        """
        try:
            if not self.model_loaded:
                if not self.load_model():
                    return False, "Не удалось загрузить модель", None
            
            print(f"🎙️  Генерация речи: '{text[:50]}...'")
            start_time = time.time()
            
            # Разбиваем длинные тексты на части для лучшего качества
            text_chunks = self.split_text_by_sentences(text)
            if len(text_chunks) > 1:
                print(f"📝 Текст разбит на {len(text_chunks)} частей для лучшего качества")
            
            output_list = []
            
            for chunk_idx, chunk_text in enumerate(text_chunks):
                if len(text_chunks) > 1:
                    print(f"   Генерация части {chunk_idx + 1}/{len(text_chunks)}: '{chunk_text[:30]}...'")
                
                # Проверяем, что текст не пустой
                if not chunk_text.strip():
                    print(f"⚠️  Пропуск пустой части {chunk_idx + 1}")
                    continue
                
                if chunk_idx == 0:  # Выводим только для первой части
                    print(f"🌐 Язык: {config.TTS_LANGUAGE} | Инструкция: {config.INSTRUCT_TEXT[:50]}...")
                
                # INSTRUCT2 inference - самый стабильный метод для фиксации языка
                chunk_output = None
                for i, audio_chunk in enumerate(self.model.inference_instruct2(
                    tts_text=chunk_text,  # Просто текст, без префиксов
                    instruct_text=config.INSTRUCT_TEXT,
                    prompt_wav=reference_audio_path,
                    stream=False,
                    speed=config.SPEECH_SPEED  # Из конфига (0.5-2.0)
                )):
                    tts_speech = audio_chunk['tts_speech']
                    
                    if chunk_output is None:
                        chunk_output = tts_speech
                    else:
                        chunk_output = torch.cat([chunk_output, tts_speech], dim=1)
                
                # Валидация chunk_output перед добавлением
                if chunk_output is not None and chunk_output.numel() > 0 and chunk_output.shape[-1] > 0:
                    # Проверяем минимальную длительность части (хотя бы 0.3 сек)
                    min_samples = int(0.3 * self.model.sample_rate)
                    if chunk_output.shape[-1] >= min_samples:
                        output_list.append(chunk_output)
                        print(f"   ✅ Часть {chunk_idx + 1}: {chunk_output.shape[-1]} samples ({chunk_output.shape[-1] / self.model.sample_rate:.2f} сек)")
                    else:
                        print(f"   ⚠️  Часть {chunk_idx + 1} слишком короткая: {chunk_output.shape[-1]} samples ({chunk_output.shape[-1] / self.model.sample_rate:.2f} сек), пропускаем")
                else:
                    print(f"   ❌ Часть {chunk_idx + 1} пустая или некорректная, пропускаем")
            
            if len(output_list) == 0:
                return False, "Модель не вернула результат", None
            
            # Объединяем части с паузами (если включено)
            if len(output_list) > 1 and config.ADD_PAUSES:
                pause_samples = int(config.PAUSE_DURATION * self.model.sample_rate)
                pause = torch.zeros(1, pause_samples)
                
                combined = []
                for idx, chunk in enumerate(output_list):
                    combined.append(chunk)
                    if idx < len(output_list) - 1:  # Не добавляем паузу после последней части
                        combined.append(pause)
                
                output = torch.cat(combined, dim=1)
            else:
                output = torch.cat(output_list, dim=1) if len(output_list) > 1 else output_list[0]
            
            # Переносим тензор на CPU перед сохранением (если был на MPS/CUDA)
            output = output.cpu()
            
            # Проверяем размер тензора
            if output.numel() == 0 or output.shape[-1] == 0:
                return False, "Модель вернула пустой аудио-тензор. Попробуйте другой текст или голосовой образец.", None
            
            # Проверяем минимальную длительность
            duration_sec = output.shape[-1] / self.model.sample_rate
            min_duration = config.MIN_GENERATED_DURATION
            
            if duration_sec < min_duration:
                return False, f"Сгенерированное аудио слишком короткое ({duration_sec:.2f} сек). Минимум {min_duration} сек. Попробуйте другой текст.", None
            
            print(f"📊 Размер аудио: {output.shape}, длительность: {duration_sec:.2f} сек")
            
            # Проверяем и нормализуем громкость
            max_val = output.abs().max()
            
            if max_val == 0:
                return False, "Модель сгенерировала тишину. Попробуйте другой текст.", None
            
            # Нормализуем громкость (если включено в конфиге)
            if config.NORMALIZE_ALL_AUDIO and max_val > 0:
                target_volume = config.AUDIO_VOLUME_BOOST
                # Ограничиваем максимум, чтобы не было клиппинга
                if target_volume > 1.0:
                    target_volume = min(target_volume, 1.8)
                
                output = output / max_val * target_volume
                new_max = output.abs().max()
                
                # Если превысили 1.0, слегка уменьшаем чтобы избежать клиппинга
                if new_max > 1.0:
                    output = output * (0.98 / new_max)
                    new_max = output.abs().max()
                
                print(f"🔊 Нормализована громкость (было: {max_val:.6f}, стало: {new_max:.3f})")
            elif max_val > 0 and max_val < 0.01:  # Для очень тихого аудио (резервная нормализация)
                output = output / max_val * 0.95
                print(f"🔊 Применена резервная нормализация (было: {max_val:.6f}, стало: 0.95)")
            
            # Сохраняем результат с правильным sample_rate из модели
            torchaudio.save(
                output_path, 
                output, 
                sample_rate=self.model.sample_rate,
                backend='soundfile'
            )
            
            generation_time = time.time() - start_time
            
            print(f"✅ Речь сгенерирована за {generation_time:.1f} секунд")
            print(f"   Сохранено в: {output_path}")
            
            return True, None, generation_time
            
        except Exception as e:
            error_msg = f"Ошибка генерации речи: {str(e)}"
            print(f"❌ {error_msg}")
            import traceback
            traceback.print_exc()
            return False, error_msg, None
    
    def generate_with_voice_id(
        self, 
        text: str,
        voice_sample_path: str,
        user_id: int
    ) -> Tuple[bool, Optional[str], Optional[float]]:
        """
        Упрощенный метод генерации по сохраненному образцу голоса
        
        Args:
            text: текст для синтеза
            voice_sample_path: путь к образцу голоса
            user_id: ID пользователя
            
        Returns:
            (success, output_path, generation_time)
        """
        try:
            # Создаем имя выходного файла
            timestamp = int(time.time())
            output_filename = f"generated_{user_id}_{timestamp}.wav"
            output_path = config.GENERATED_PATH / output_filename
            
            # Генерируем
            success, error_msg, gen_time = self.generate_speech(
                text=text,
                reference_audio_path=voice_sample_path,
                output_path=str(output_path),
                prompt_text=None
            )
            
            if success:
                return True, str(output_path), gen_time
            else:
                return False, error_msg, None
                
        except Exception as e:
            return False, f"Ошибка: {str(e)}", None
    
    def cleanup(self):
        """
        Очистка ресурсов
        """
        if self.device.type == "mps":
            torch.mps.empty_cache()
        elif self.device.type == "cuda":
            torch.cuda.empty_cache()
        
        print("🧹 Кэш памяти очищен")
