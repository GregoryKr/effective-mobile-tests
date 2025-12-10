from playwright.sync_api import Page, expect
from config import config
import time


class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = config.BASE_URL
        self.timeout = 10000  # 10 секунд по умолчанию

    def navigate(self, url: str = None):
        """Переход на страницу"""
        target_url = url if url else self.base_url
        self.page.goto(target_url)
        self.wait_for_page_load()

    def wait_for_page_load(self):
        """Ожидание загрузки страницы"""
        self.page.wait_for_load_state("networkidle")

    def get_current_url(self):
        """Получение текущего URL"""
        return self.page.url

    def click_element(self, selector: str):
        """Клик по элементу с ожиданием"""
        self.page.wait_for_selector(selector, timeout=self.timeout)
        self.page.click(selector)

    def is_element_visible(self, selector: str, timeout: int = None):
        """Проверка видимости элемента"""
        timeout = timeout or self.timeout
        try:
            self.page.wait_for_selector(selector, state="visible", timeout=timeout)
            return True
        except:
            return False

    def take_screenshot(self, name: str = "screenshot"):
        """Сделать скриншот"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"{name}_{timestamp}.png"
        self.page.screenshot(path=f"screenshots/{filename}", full_page=True)
        return filename