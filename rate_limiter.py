import time

class RateLimiter:
    """Ограничитель частоты запросов"""
    
    def __init__(self, max_calls: int = 10, time_window: int = 60):
        self.user_requests = {}
        self.max_calls = max_calls
        self.time_window = time_window
    
    def check_limit(self, user_id: int) -> bool:
        """Проверить, не превышен ли лимит запросов"""
        current_time = time.time()
        
        if user_id not in self.user_requests:
            self.user_requests[user_id] = []
        
        # Удаляем старые запросы
        self.user_requests[user_id] = [
            req_time for req_time in self.user_requests[user_id]
            if current_time - req_time < self.time_window
        ]
        
        if len(self.user_requests[user_id]) >= self.max_calls:
            return False
        
        self.user_requests[user_id].append(current_time)
        return True