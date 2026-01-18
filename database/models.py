"""
Модели базы данных
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, Float
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class VoiceSample(Base):
    """
    Модель для хранения образцов голоса пользователей
    """
    __tablename__ = "voice_samples"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True)  # Telegram user ID
    voice_id = Column(String(100), unique=True, nullable=False, index=True)  # Уникальный ID голоса
    audio_path = Column(String(500), nullable=False)  # Путь к аудиофайлу
    duration = Column(Float, nullable=False)  # Длительность в секундах
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)  # Активен ли образец
    
    def __repr__(self):
        return f"<VoiceSample(id={self.id}, user_id={self.user_id}, voice_id='{self.voice_id}')>"


class GenerationHistory(Base):
    """
    История генераций для статистики и отладки
    """
    __tablename__ = "generation_history"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=False, index=True)
    voice_id = Column(String(100), nullable=False)
    text = Column(String(1000), nullable=False)  # Текст для генерации
    audio_path = Column(String(500), nullable=True)  # Путь к сгенерированному файлу
    duration = Column(Float, nullable=True)  # Длительность сгенерированного аудио
    generation_time = Column(Float, nullable=True)  # Время генерации в секундах
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    success = Column(Boolean, default=True, nullable=False)
    error_message = Column(String(500), nullable=True)
    
    def __repr__(self):
        return f"<GenerationHistory(id={self.id}, user_id={self.user_id}, success={self.success})>"
