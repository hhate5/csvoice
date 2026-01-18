"""
Главный файл для запуска Telegram бота
"""
import asyncio
import logging
import sys
from pathlib import Path

# Добавляем корневую директорию в путь
sys.path.insert(0, str(Path(__file__).parent.parent))

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
try:
    from aiogram.enums import ParseMode
except ImportError:
    # Для старых версий aiogram
    ParseMode = None

import config
from database import init_db
from .handlers import router


# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)


async def on_startup():
    """
    Действия при запуске бота
    """
    logger.info("🚀 Запуск бота...")
    
    # Инициализация базы данных
    init_db()
    
    # Валидация конфигурации
    try:
        config.validate_config()
    except ValueError as e:
        logger.error(f"❌ Ошибка конфигурации: {e}")
        sys.exit(1)
    
    logger.info("✅ Бот готов к работе!")


async def on_shutdown():
    """
    Действия при остановке бота
    """
    logger.info("🛑 Остановка бота...")
    
    # Очистка ресурсов
    from .handlers import voice_cloner
    voice_cloner.cleanup()
    
    logger.info("👋 Бот остановлен")


async def main():
    """
    Основная функция
    """
    # Создаем бота
    if ParseMode:
        bot = Bot(token=config.TELEGRAM_BOT_TOKEN, parse_mode=ParseMode.HTML)
    else:
        bot = Bot(token=config.TELEGRAM_BOT_TOKEN)
    
    # Создаем диспетчер с хранилищем в памяти
    dp = Dispatcher(storage=MemoryStorage())
    
    # Регистрируем роутер
    dp.include_router(router)
    
    # Регистрируем обработчики запуска/остановки
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)
    
    # Запускаем polling
    try:
        await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())
    except KeyboardInterrupt:
        logger.info("Получен сигнал остановки")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("👋 Бот остановлен пользователем")
