import sqlite3
import logging
from contextlib import closing
from typing import Dict, List, Optional, Any

from config.settings import settings

logger = logging.getLogger(__name__)

class Database:
    """Класс для работы с SQLite базой данных"""
    
    def __init__(self, db_file: str = settings.DB_FILE):
        self.db_file = db_file
        self._cache = {}
        self._cache_time = {}
        self.init_database()
        self.check_and_fix_database()
    
    def get_connection(self):
        """Получить соединение с базой данных"""
        conn = sqlite3.connect(self.db_file, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_database(self):
        """Инициализация таблиц базы данных"""
        with closing(self.get_connection()) as conn:
            cursor = conn.cursor()
            
            # Настройки мероприятия
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS event_settings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    setting_key VARCHAR(50) UNIQUE NOT NULL,
                    setting_value TEXT NOT NULL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Остальные таблицы...
            
            conn.commit()
            logger.info("✅ Таблицы SQLite базы данных инициализированы")
    
    # Остальные методы остаются, но будут разделены по классам
    
    def _get_from_cache(self, key: str) -> Optional[Any]:
        """Получить данные из кеша"""
        if key in self._cache and time.time() - self._cache_time.get(key, 0) < CACHE_TTL:
            return self._cache[key]
        return None
    
    def _set_to_cache(self, key: str, value: Any):
        """Сохранить данные в кеш"""
        self._cache[key] = value
        self._cache_time[key] = time.time()