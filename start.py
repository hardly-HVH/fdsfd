from telegram import Update
from telegram.ext import ContextTypes
from config.settings import settings
from config.constants import *
from database.db_handler import Database
from keyboards.main import get_role_selection_keyboard, get_main_menu_keyboard

db = Database()

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Обработчик команды /start"""
    try:
        user = update.effective_user
        
        # Добавляем/обновляем пользователя
        db.add_user(
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name
        )
        
        # Определяем роль
        role = "user"
        if user.id in settings.ADMIN_IDS:
            role = "admin"
        elif user.id in settings.PROMOTER_IDS:
            role = "promoter"
        
        context.user_data['user_role'] = role
        
        # Показываем соответствующую клавиатуру
        if role in ["admin", "promoter"]:
            await update.message.reply_text(
                f"🎉 Добро пожаловать в SMILE PARTY!\n\n"
                f"Пожалуйста, выберите, как вы хотите войти:",
                reply_markup=get_role_selection_keyboard(user.id),
                parse_mode="Markdown"
            )
            return ROLE_SELECTION
        else:
            await update.message.reply_text(
                f"🎉 Добро пожаловать в SMILE PARTY!\n\n"
                f"Выберите действие:",
                reply_markup=get_main_menu_keyboard(role),
                parse_mode="Markdown"
            )
            return MAIN_MENU
            
    except Exception as e:
        logger.error(f"Ошибка в start_command: {e}")
        await update.message.reply_text("❌ Произошла ошибка при запуске бота.")
        return MAIN_MENU