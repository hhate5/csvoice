"""
Обработчики команд и сообщений бота
"""
import os
import time
from pathlib import Path
from datetime import datetime, timedelta
from collections import defaultdict
from typing import Optional

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile
from aiogram.filters import Command, StateFilter
from aiogram.fsm.context import FSMContext

import config
from .states import VoiceRegistration, TextGeneration
from .keyboards import (
    main_menu_keyboard, 
    cancel_keyboard, 
    voice_actions_keyboard,
    confirm_delete_keyboard
)
from database import get_session
from database.models import VoiceSample, GenerationHistory
from cosyvoice_service import AudioProcessor, VoiceCloner


# Создаем роутер
router = Router()

# Глобальные объекты для работы с аудио и моделью
audio_processor = AudioProcessor()
voice_cloner = VoiceCloner()

# Rate limiting: user_id -> список timestamp'ов запросов
user_requests = defaultdict(list)


def check_rate_limit(user_id: int) -> bool:
    """
    Проверка ограничения частоты запросов
    """
    now = datetime.now()
    cutoff = now - timedelta(minutes=1)
    
    # Удаляем старые запросы
    user_requests[user_id] = [
        ts for ts in user_requests[user_id] 
        if ts > cutoff
    ]
    
    # Проверяем лимит
    if len(user_requests[user_id]) >= config.MAX_GENERATIONS_PER_MINUTE:
        return False
    
    # Добавляем текущий запрос
    user_requests[user_id].append(now)
    return True


@router.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    """
    Обработчик команды /start
    """
    await state.clear()
    
    welcome_text = (
        "👋 Привет! Я бот для клонирования голоса с использованием CosyVoice3.\n\n"
        "🎯 Что я умею:\n"
        "• Клонировать ваш голос из короткого образца\n"
        "• Генерировать речь вашим голосом по любому тексту\n"
        "• Сохранять несколько образцов голоса\n\n"
        "📝 Как использовать:\n"
        "1. Нажмите '🎤 Добавить голос'\n"
        "2. Отправьте голосовое сообщение (5-20 сек чистой речи)\n"
        "3. После успешного сохранения просто отправьте текст\n"
        "4. Получите аудио с вашим голосом!\n\n"
        "⚙️ Команды:\n"
        "/add_voice - добавить новый образец голоса\n"
        "/my_voices - список сохраненных голосов\n"
        "/help - справка\n"
    )
    
    await message.answer(welcome_text, reply_markup=main_menu_keyboard())


@router.message(Command("help"))
async def cmd_help(message: Message):
    """
    Справка
    """
    help_text = (
        "❓ Справка по использованию\n\n"
        "🎤 Добавление голоса:\n"
        "Отправьте голосовое сообщение длительностью 5-20 секунд. "
        "Важно: запись должна быть чистой, без фонового шума, "
        "говорите четко и естественно.\n\n"
        "✍️ Генерация речи:\n"
        "После добавления голоса просто отправьте текст (до 500 символов). "
        "Бот сгенерирует аудио вашим голосом.\n\n"
        "⏱️ Ограничения:\n"
        f"• Максимум {config.MAX_GENERATIONS_PER_MINUTE} генераций в минуту\n"
        f"• Длина текста до {config.MAX_TEXT_LENGTH} символов\n"
        f"• Аудио образец: {config.MIN_AUDIO_DURATION}-{config.MAX_AUDIO_DURATION} секунд\n\n"
        "💡 Советы:\n"
        "• Записывайте образец в тихом месте\n"
        "• Говорите естественно, не спешите\n"
        "• Чем качественнее образец, тем лучше результат\n"
    )
    
    await message.answer(help_text)


@router.message(Command("add_voice"))
@router.message(F.text == "🎤 Добавить голос")
async def cmd_add_voice(message: Message, state: FSMContext):
    """
    Начало процесса добавления голоса
    """
    await state.set_state(VoiceRegistration.waiting_for_sample)
    
    instruction_text = (
        "🎙️ Отправьте голосовое сообщение для создания образца вашего голоса.\n\n"
        "📋 Требования:\n"
        f"• Длительность: {config.MIN_AUDIO_DURATION}-{config.MAX_AUDIO_DURATION} секунд\n"
        "• Говорите четко и естественно\n"
        "• Запись без фонового шума\n"
        "• Можно использовать голосовое сообщение или аудиофайл\n\n"
        "💡 Что говорить: любой текст, главное - чтобы это был ваш естественный голос."
    )
    
    await message.answer(instruction_text, reply_markup=cancel_keyboard())


@router.message(VoiceRegistration.waiting_for_sample, F.voice | F.audio)
async def process_voice_sample(message: Message, state: FSMContext):
    """
    Обработка голосового образца
    """
    user_id = message.from_user.id
    
    # Отправляем сообщение о начале обработки
    status_msg = await message.answer("⏳ Обрабатываю ваш голосовой образец...")
    
    try:
        # Скачиваем файл
        if message.voice:
            file = message.voice
        elif message.audio:
            file = message.audio
        else:
            await status_msg.edit_text("❌ Неподдерживаемый формат файла")
            return
        
        # Скачиваем во временную директорию
        temp_path = config.STORAGE_PATH / f"temp_{user_id}_{int(time.time())}.ogg"
        await message.bot.download(file, destination=temp_path)
        
        # Обрабатываем аудио
        success, result, duration = audio_processor.process_telegram_voice(
            str(temp_path), 
            user_id
        )
        
        # Удаляем временный файл
        temp_path.unlink(missing_ok=True)
        
        if not success:
            await status_msg.edit_text(f"❌ Ошибка обработки аудио:\n{result}")
            return
        
        output_path = result
        
        # Создаем voice_id
        voice_id = voice_cloner.create_voice_id(user_id)
        
        # Регистрируем голос в модели
        await status_msg.edit_text("🔄 Регистрирую голос в модели...")
        clone_success, clone_error = voice_cloner.clone_voice(output_path, voice_id)
        
        if not clone_success:
            await status_msg.edit_text(f"❌ Ошибка регистрации голоса:\n{clone_error}")
            # Удаляем файл
            Path(output_path).unlink(missing_ok=True)
            return
        
        # Сохраняем в базу данных
        with get_session() as session:
            # Деактивируем предыдущие голоса пользователя
            session.query(VoiceSample).filter_by(
                user_id=user_id, 
                is_active=True
            ).update({"is_active": False})
            
            # Создаем новый образец
            voice_sample = VoiceSample(
                user_id=user_id,
                voice_id=voice_id,
                audio_path=output_path,
                duration=duration,
                is_active=True
            )
            session.add(voice_sample)
        
        # Успех!
        await status_msg.edit_text(
            f"✅ Голос успешно сохранен!\n\n"
            f"🎵 Длительность: {duration:.1f} сек\n"
            f"🆔 ID: {voice_id}\n\n"
            f"Теперь просто отправьте текст, и я озвучу его вашим голосом!"
        )
        
        # Переходим в состояние готовности к генерации
        await state.set_state(TextGeneration.ready)
        await state.update_data(voice_id=voice_id)
        
        # Возвращаем главное меню
        await message.answer(
            "📝 Отправьте текст для генерации:",
            reply_markup=main_menu_keyboard()
        )
        
    except Exception as e:
        await status_msg.edit_text(f"❌ Произошла ошибка: {str(e)}")
        import traceback
        traceback.print_exc()


@router.message(F.text == "❌ Отмена")
async def cancel_action(message: Message, state: FSMContext):
    """
    Отмена текущего действия
    """
    await state.clear()
    await message.answer(
        "❌ Действие отменено",
        reply_markup=main_menu_keyboard()
    )


@router.message(Command("my_voices"))
@router.message(F.text == "📋 Мои голоса")
async def cmd_my_voices(message: Message):
    """
    Список сохраненных голосов пользователя
    """
    user_id = message.from_user.id
    
    with get_session() as session:
        voices = session.query(VoiceSample).filter_by(user_id=user_id).order_by(
            VoiceSample.created_at.desc()
        ).all()
        
        if not voices:
            await message.answer(
                "У вас пока нет сохраненных голосов.\n"
                "Нажмите '🎤 Добавить голос' для создания первого образца."
            )
            return
        
        text = "🎤 Ваши сохраненные голоса:\n\n"
        
        for i, voice in enumerate(voices, 1):
            status = "✅ Активен" if voice.is_active else "⚪️ Неактивен"
            created = voice.created_at.strftime("%d.%m.%Y %H:%M")
            
            text += (
                f"{i}. {status}\n"
                f"   🆔 ID: {voice.voice_id}\n"
                f"   ⏱ Длительность: {voice.duration:.1f}с\n"
                f"   📅 Создан: {created}\n\n"
            )
        
        await message.answer(text)
        
        # Отправляем кнопки для каждого голоса
        for i, voice in enumerate(voices[:5], 1):  # Показываем кнопки для первых 5
            status = "✅ Активен" if voice.is_active else "⚪️ Неактивен"
            created = voice.created_at.strftime("%d.%m %H:%M")
            
            await message.answer(
                f"{i}. {status} | {created} | {voice.duration:.1f}с",
                reply_markup=voice_actions_keyboard(voice.voice_id)
            )


@router.message(F.text & ~F.text.startswith("/"))
async def process_text_for_generation(message: Message, state: FSMContext):
    """
    Обработка текста для генерации речи
    """
    user_id = message.from_user.id
    text = message.text
    
    # Проверяем кнопки меню
    if text in ["🎤 Добавить голос", "📋 Мои голоса", "❓ Помощь", "❌ Отмена"]:
        return
    
    # Проверяем длину текста
    if len(text) > config.MAX_TEXT_LENGTH:
        await message.answer(
            f"❌ Текст слишком длинный. Максимум {config.MAX_TEXT_LENGTH} символов, "
            f"у вас {len(text)}."
        )
        return
    
    # Проверяем rate limit
    if not check_rate_limit(user_id):
        await message.answer(
            f"⏸ Слишком много запросов. "
            f"Максимум {config.MAX_GENERATIONS_PER_MINUTE} генераций в минуту. "
            f"Пожалуйста, подождите немного."
        )
        return
    
    # Получаем активный голос пользователя
    with get_session() as session:
        voice_sample = session.query(VoiceSample).filter_by(
            user_id=user_id,
            is_active=True
        ).first()
        
        if not voice_sample:
            await message.answer(
                "❌ У вас нет активного голоса.\n"
                "Сначала добавьте образец голоса: /add_voice"
            )
            return
        
        # Отсоединяем от сессии
        session.expunge(voice_sample)
    
    # Генерируем речь
    status_msg = await message.answer("🔄 Генерирую речь, это может занять 15-30 секунд...")
    
    start_time = time.time()
    success, result, gen_time = voice_cloner.generate_with_voice_id(
        text=text,
        voice_sample_path=voice_sample.audio_path,
        user_id=user_id
    )
    
    if not success:
        await status_msg.edit_text(f"❌ Ошибка генерации:\n{result}")
        
        # Сохраняем в историю
        with get_session() as session:
            history = GenerationHistory(
                user_id=user_id,
                voice_id=voice_sample.voice_id,
                text=text,
                success=False,
                error_message=result
            )
            session.add(history)
        return
    
    output_path = result
    
    try:
        # Отправляем аудио пользователю
        audio_file = FSInputFile(output_path)
        await message.answer_voice(audio_file)
        
        # Удаляем сообщение о статусе
        await status_msg.delete()
        
        # Отправляем информацию
        await message.answer(
            f"✅ Готово!\n"
            f"⏱ Время генерации: {gen_time:.1f} сек\n"
            f"📝 Символов: {len(text)}"
        )
        
        # Сохраняем в историю
        duration = audio_processor.get_audio_duration(output_path)
        with get_session() as session:
            history = GenerationHistory(
                user_id=user_id,
                voice_id=voice_sample.voice_id,
                text=text,
                audio_path=output_path,
                duration=duration,
                generation_time=gen_time,
                success=True
            )
            session.add(history)
        
    except Exception as e:
        await status_msg.edit_text(f"❌ Ошибка отправки аудио: {str(e)}")
    
    finally:
        # Опционально: удаляем временный файл
        # Path(output_path).unlink(missing_ok=True)
        pass


@router.callback_query(F.data.startswith("activate_"))
async def callback_activate_voice(callback: CallbackQuery):
    """
    Активация голоса
    """
    voice_id = callback.data.replace("activate_", "")
    user_id = callback.from_user.id
    
    with get_session() as session:
        # Деактивируем все голоса
        session.query(VoiceSample).filter_by(user_id=user_id).update({"is_active": False})
        
        # Активируем выбранный
        voice = session.query(VoiceSample).filter_by(voice_id=voice_id).first()
        if voice:
            voice.is_active = True
            created = voice.created_at.strftime("%d.%m.%Y %H:%M")
            await callback.answer("✅ Голос активирован")
            await callback.message.edit_text(
                f"✅ Голос активирован\n\n"
                f"📅 Создан: {created}\n"
                f"⏱ Длительность: {voice.duration:.1f}с"
            )
        else:
            await callback.answer("❌ Голос не найден", show_alert=True)


@router.callback_query(F.data.startswith("delete_"))
async def callback_delete_voice(callback: CallbackQuery):
    """
    Запрос подтверждения удаления
    """
    voice_id = callback.data.replace("delete_", "")
    user_id = callback.from_user.id
    
    with get_session() as session:
        voice = session.query(VoiceSample).filter_by(voice_id=voice_id, user_id=user_id).first()
        if voice:
            created = voice.created_at.strftime("%d.%m.%Y %H:%M")
            await callback.message.edit_text(
                f"⚠️ Вы уверены, что хотите удалить голос?\n\n"
                f"📅 Создан: {created}\n"
                f"⏱ Длительность: {voice.duration:.1f}с\n\n"
                f"Это действие нельзя отменить.",
                reply_markup=confirm_delete_keyboard(voice_id)
            )
        else:
            await callback.answer("❌ Голос не найден", show_alert=True)


@router.callback_query(F.data.startswith("confirm_delete_"))
async def callback_confirm_delete(callback: CallbackQuery):
    """
    Подтверждение удаления голоса
    """
    voice_id = callback.data.replace("confirm_delete_", "")
    user_id = callback.from_user.id
    
    with get_session() as session:
        voice = session.query(VoiceSample).filter_by(
            voice_id=voice_id,
            user_id=user_id
        ).first()
        
        if voice:
            # Удаляем файл
            try:
                Path(voice.audio_path).unlink(missing_ok=True)
            except:
                pass
            
            # Удаляем из БД
            session.delete(voice)
            
            await callback.answer("✅ Голос удален")
            await callback.message.edit_text(f"🗑 Голос {voice_id[:16]}... удален")
        else:
            await callback.answer("❌ Голос не найден", show_alert=True)


@router.callback_query(F.data == "cancel_delete")
async def callback_cancel_delete(callback: CallbackQuery):
    """
    Отмена удаления
    """
    await callback.answer("Отменено")
    await callback.message.edit_text("❌ Удаление отменено")
