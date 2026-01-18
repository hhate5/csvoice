"""
Клавиатуры для бота
"""
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


def main_menu_keyboard() -> ReplyKeyboardMarkup:
    """
    Главное меню бота
    """
    keyboard = [
        [KeyboardButton(text="🎤 Добавить голос")],
        [KeyboardButton(text="📋 Мои голоса"), KeyboardButton(text="❓ Помощь")]
    ]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


def cancel_keyboard() -> ReplyKeyboardMarkup:
    """
    Клавиатура с кнопкой отмены
    """
    keyboard = [[KeyboardButton(text="❌ Отмена")]]
    return ReplyKeyboardMarkup(keyboard=keyboard, resize_keyboard=True)


def voice_actions_keyboard(voice_id: str) -> InlineKeyboardMarkup:
    """
    Действия с конкретным голосом
    """
    keyboard = [
        [
            InlineKeyboardButton(text="✅ Активировать", callback_data=f"activate_{voice_id}"),
            InlineKeyboardButton(text="🗑 Удалить", callback_data=f"delete_{voice_id}")
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)


def confirm_delete_keyboard(voice_id: str) -> InlineKeyboardMarkup:
    """
    Подтверждение удаления
    """
    keyboard = [
        [
            InlineKeyboardButton(text="✅ Да, удалить", callback_data=f"confirm_delete_{voice_id}"),
            InlineKeyboardButton(text="❌ Отмена", callback_data="cancel_delete")
        ]
    ]
    return InlineKeyboardMarkup(inline_keyboard=keyboard)
