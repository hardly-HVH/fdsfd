from dataclasses import dataclass
from datetime import datetime
from typing import Optional

@dataclass
class User:
    """Модель пользователя"""
    user_id: int
    username: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role: str = "user"
    joined_at: Optional[datetime] = None
    last_active: Optional[datetime] = None
    is_active: bool = True
    request_count: int = 0

@dataclass
class Order:
    """Модель заказа"""
    order_id: str
    order_code: str
    user_id: int
    user_name: str
    user_email: str
    group_size: int
    ticket_type: str = "standard"
    total_amount: int = 0
    status: str = "active"
    created_at: Optional[datetime] = None

@dataclass
class Ticket:
    """Модель билета"""
    ticket_id: str
    order_id: str
    order_code: str
    guest_name: str
    ticket_type: str = "standard"
    ticket_number: int = 1
    status: str = "active"
    scanned_at: Optional[datetime] = None