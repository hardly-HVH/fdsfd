import re

def validate_email(email: str) -> bool:
    """Проверка валидности email"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))

def validate_name(name: str) -> bool:
    """Проверка валидности имени"""
    if len(name) < 2 or len(name) > 100:
        return False
    pattern = r'^[a-zA-Zа-яА-ЯёЁ\s\-\'\.]+$'
    return bool(re.match(pattern, name))

def sanitize_input(text: str, max_length: int = 500) -> str:
    """Очистка ввода от потенциально опасных символов"""
    import html
    if not text:
        return ""
    text = html.escape(text)
    if len(text) > max_length:
        text = text[:max_length]
    return text.strip()