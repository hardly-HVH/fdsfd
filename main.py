#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ==================== SMILE PARTY BOT ====================

import warnings
warnings.filterwarnings("ignore", message="If 'per_message=False'")

import logging
from telegram.ext import Application, CommandHandler, ConversationHandler

# Импорт настроек
from config.settings import settings
from config.constants import *

# Импорт обработчиков
from handlers.start import start_command
from handlers.admin import admin_handlers
from handlers.promoter import promoter_handlers
from handlers.user import user_handlers
from handlers.qr_handler import qr_handlers

# Настройка логирования
def setup_logging():
    """Настройка логирования"""
    logging.basicConfig(
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        level=logging.INFO,
        handlers=[
            logging.FileHandler('bot.log', encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    return logging.getLogger(__name__)

def main() -> None:
    """Основная функция запуска бота"""
    logger = setup_logging()
    logger.info("🚀 Запуск SMILE PARTY Bot...")
    
    # Проверяем наличие токена
    if not settings.BOT_TOKEN:
        logger.error("❌ Токен бота не найден! Проверьте файл .env")
        return
    
    # Создаем приложение
    application = Application.builder().token(settings.BOT_TOKEN).build()
    
    # Настраиваем ConversationHandler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start_command)],
        states={
            ROLE_SELECTION: admin_handlers.get_role_handlers() + promoter_handlers.get_role_handlers(),
            MAIN_MENU: user_handlers.get_main_handlers(),
            # ... остальные состояния
        },
        fallbacks=[CommandHandler("cancel", cancel_command)]
    )
    
    # Добавляем обработчики
    application.add_handler(conv_handler)
    
    # Запускаем бота
    application.run_polling(allowed_updates="update_id", drop_pending_updates=True)

if __name__ == '__main__':
    main()