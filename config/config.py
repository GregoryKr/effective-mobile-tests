import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    """Класс конфигурации проекта"""
    BASE_URL: str = "https://www.effective-mobile.ru"
    HEADLESS: bool = False
    SLOW_MO: int = int(os.getenv("SLOW_MO", "100"))
    TIMEOUT: int = int(os.getenv("TIMEOUT", "10000"))
    SCREENSHOTS_DIR: str = os.getenv("SCREENSHOTS_DIR", "screenshots")

    # URL для проверки
    ABOUT_URL: str = f"{BASE_URL}/#about"
    CONTACTS_URL: str = f"{BASE_URL}/#contact"
    SERVICES_URL: str = f"{BASE_URL}/#services"
    FEEDBACK_URL: str = f"{BASE_URL}/#testimonials"
    CAREER_URL: str = f"{BASE_URL}/#specializations"

    @property
    def test_data(self):
        """Тестовые данные"""
        return {
            "navigation_links": [
                ("О нас", self.ABOUT_URL),
                ("Услуги", self.SERVICES_URL),
                ("Отзывы", self.FEEDBACK_URL),
                ("Контакты", self.CONTACTS_URL),
                ("Вакансии", self.CAREER_URL)
            ]
        }