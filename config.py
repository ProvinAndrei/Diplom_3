class Config:
    def __init__(self):
        self.base_url = 'https://stellarburgers.education-services.ru/'
        # Используем конкатенацию для лучшей поддерживаемости
        self.login_url = f'{self.base_url.rstrip("/")}/login'
        self.order_feed_url = f'{self.base_url.rstrip("/")}/feed'

    def get_url(self, endpoint):
        """Получить полный URL для эндпоинта"""
        return f'{self.base_url.rstrip("/")}/{endpoint.lstrip("/")}'
