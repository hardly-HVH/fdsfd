import os
from dotenv import load_dotenv

# Загружаем переменные из .env
load_dotenv()

class Settings:
    """Настройки приложения"""
    
    # Токен бота
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    
    # ID администраторов
    ADMIN_IDS = [int(id.strip()) for id in os.getenv("ADMIN_IDS", "").split(",") if id.strip()]
    
    # ID промоутеров
    PROMOTER_IDS = [int(id.strip()) for id in os.getenv("PROMOTER_IDS", "").split(",") if id.strip()]
    
    # ID сканеров
    SCANNER_IDS = [int(id.strip()) for id in os.getenv("SCANNER_IDS", "").split(",") if id.strip()]
    
    # ID каналов и чатов
    CLOSED_ORDERS_CHANNEL_ID = int(os.getenv("CLOSED_ORDERS_CHANNEL_ID"))
    REFUND_ORDERS_CHANNEL_ID = int(os.getenv("REFUND_ORDERS_CHANNEL_ID"))
    PROMOTERS_CHAT_ID = int(os.getenv("PROMOTERS_CHAT_ID"))
    LISTS_CHANNEL_ID = int(os.getenv("LISTS_CHANNEL_ID"))
    LOGS_CHANNEL_ID = int(os.getenv("LOGS_CHANNEL_ID"))
    
    # Файл базы данных
    DB_FILE = os.getenv("DB_FILE", "smile_party_bot.db")
    
    # Типы билетов
    TICKET_TYPES = {
        "standard": {
            "name": "Танцпол 🎟",
            "price_standard": 450,
            "price_group": 350
        },
        "vip": {
            "name": "VIP 🎩",
            "price": 650
        }
    }

settings = Settings()