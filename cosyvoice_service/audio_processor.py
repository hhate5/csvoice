"""
Обработчик аудиофайлов
"""
import os
import tempfile
from pathlib import Path
from typing import Tuple, Optional
import soundfile as sf
import librosa
import numpy as np
from pydub import AudioSegment
import config


class AudioProcessor:
    """
    Класс для обработки и валидации аудиофайлов
    """
    
    def __init__(self):
        self.target_sr = config.SAMPLE_RATE
        self.min_duration = config.MIN_AUDIO_DURATION
        self.max_duration = config.MAX_AUDIO_DURATION
    
    def validate_audio(self, audio_path: str) -> Tuple[bool, Optional[str]]:
        """
        Валидация аудиофайла
        
        Returns:
            (is_valid, error_message)
        """
        try:
            # Загружаем аудио
            audio, sr = librosa.load(audio_path, sr=None)
            duration = len(audio) / sr
            
            # Проверяем длительность
            if duration < self.min_duration:
                return False, f"Аудио слишком короткое. Минимум {self.min_duration} секунд, получено {duration:.1f} сек"
            
            if duration > self.max_duration:
                return False, f"Аудио слишком длинное. Максимум {self.max_duration} секунд, получено {duration:.1f} сек"
            
            # Проверяем наличие тишины
            rms = librosa.feature.rms(y=audio)[0]
            mean_rms = np.mean(rms)
            
            if mean_rms < 0.01:  # Практически тишина
                return False, "Аудио содержит только тишину. Пожалуйста, запишите громче"
            
            return True, None
            
        except Exception as e:
            return False, f"Ошибка при обработке аудио: {str(e)}"
    
    def convert_to_wav(self, input_path: str, output_path: str) -> bool:
        """
        Конвертация аудио в WAV формат с нужными параметрами
        
        Args:
            input_path: путь к исходному файлу
            output_path: путь для сохранения WAV
            
        Returns:
            True если успешно
        """
        try:
            # Определяем формат входного файла
            ext = Path(input_path).suffix.lower()
            
            # Используем pydub для конвертации различных форматов
            if ext in ['.ogg', '.oga', '.opus']:
                # Telegram voice messages обычно в OGG/OPUS
                audio = AudioSegment.from_file(input_path, format="ogg")
            elif ext in ['.mp3']:
                audio = AudioSegment.from_mp3(input_path)
            elif ext in ['.m4a', '.mp4']:
                audio = AudioSegment.from_file(input_path, format="m4a")
            elif ext in ['.wav']:
                audio = AudioSegment.from_wav(input_path)
            else:
                # Пробуем автоматическое определение
                audio = AudioSegment.from_file(input_path)
            
            # Конвертируем в моно
            if audio.channels > 1:
                audio = audio.set_channels(1)
            
            # Устанавливаем частоту дискретизации
            audio = audio.set_frame_rate(self.target_sr)
            
            # Сохраняем как WAV
            audio.export(output_path, format="wav")
            
            return True
            
        except Exception as e:
            print(f"❌ Ошибка конвертации аудио: {e}")
            return False
    
    def load_audio_for_model(self, audio_path: str) -> Tuple[np.ndarray, int]:
        """
        Загрузка аудио для подачи в модель
        
        Returns:
            (waveform, sample_rate)
        """
        audio, sr = librosa.load(audio_path, sr=self.target_sr, mono=True)
        return audio, sr
    
    def get_audio_duration(self, audio_path: str) -> float:
        """
        Получить длительность аудио в секундах
        """
        try:
            audio, sr = librosa.load(audio_path, sr=None)
            return len(audio) / sr
        except Exception as e:
            print(f"❌ Ошибка при получении длительности: {e}")
            return 0.0
    
    def save_audio(self, audio_data: np.ndarray, output_path: str, sample_rate: int = None) -> bool:
        """
        Сохранение аудио в файл
        
        Args:
            audio_data: numpy array с аудио данными
            output_path: путь для сохранения
            sample_rate: частота дискретизации
        """
        try:
            if sample_rate is None:
                sample_rate = self.target_sr
            
            sf.write(output_path, audio_data, sample_rate)
            return True
            
        except Exception as e:
            print(f"❌ Ошибка сохранения аудио: {e}")
            return False
    
    def process_telegram_voice(self, telegram_file_path: str, user_id: int) -> Tuple[bool, Optional[str], Optional[float]]:
        """
        Обработка голосового сообщения из Telegram
        
        Args:
            telegram_file_path: путь к скачанному файлу из Telegram
            user_id: ID пользователя
            
        Returns:
            (success, output_path, duration)
        """
        try:
            # Создаем имя выходного файла
            timestamp = int(os.path.getmtime(telegram_file_path))
            output_filename = f"user_{user_id}_{timestamp}.wav"
            output_path = config.VOICE_SAMPLES_PATH / output_filename
            
            # Конвертируем в WAV
            if not self.convert_to_wav(telegram_file_path, str(output_path)):
                return False, None, None
            
            # Валидируем
            is_valid, error_msg = self.validate_audio(str(output_path))
            if not is_valid:
                # Удаляем невалидный файл
                output_path.unlink(missing_ok=True)
                return False, error_msg, None
            
            # Получаем длительность
            duration = self.get_audio_duration(str(output_path))
            
            return True, str(output_path), duration
            
        except Exception as e:
            return False, f"Ошибка обработки: {str(e)}", None
