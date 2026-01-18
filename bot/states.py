"""
FSM состояния для бота
"""
from aiogram.fsm.state import State, StatesGroup


class VoiceRegistration(StatesGroup):
    """
    Состояния для регистрации голоса
    """
    waiting_for_sample = State()  # Ожидание аудио образца


class TextGeneration(StatesGroup):
    """
    Состояния для генерации речи
    """
    ready = State()  # Готов к генерации (есть активный голос)
