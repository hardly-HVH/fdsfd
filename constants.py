# Состояния диалога
(
    ROLE_SELECTION,
    MAIN_MENU,
    BUY_TICKET_TYPE,
    BUY_NAME,
    BUY_EMAIL,
    BUY_GUESTS,
    BUY_CONFIRM,
    ADMIN_MENU,
    PROMOTER_MENU,
    ADMIN_EDIT,
    ADMIN_EDIT_TEXT,
    PROMOTER_VIEW_ORDER,
    PROMOTER_DEFERRED,
    ADMIN_RESET_STATS,
    SCAN_QR_MODE,
    ADMIN_CREATE_PROMO,
    ADMIN_VIEW_PROMO,
    ADMIN_BROADCAST,
    ADMIN_DASHBOARD,
    ADMIN_EXPORT_DATA
) = range(20)

# Максимальная длина сообщения
MAX_MESSAGE_LENGTH = 4000

# Время жизни кеша (в секундах)
CACHE_TTL = 60

# Настройки рейт-лимитера
RATE_LIMIT_USER = {"max_calls": 15, "time_window": 60}
RATE_LIMIT_ADMIN = {"max_calls": 50, "time_window": 60}