from pages.base_page import BasePage
from playwright.sync_api import expect
import allure


class MainPage(BasePage):
    # Локаторы для навигации
    ABOUT_LINK = "//a[contains(text(), 'О нас') or contains(@href, '#about')]"
    SERVICES_LINK = "//a[contains(text(), 'Услуги') or contains(@href, '#services')]"
    FEEDBACK_LINK = "//a[contains(text(), 'Отзывы') or contains(@href, '#testimonials')]"
    CONTACTS_LINK = "//a[contains(text(), 'Контакты') or contains(@href, '#contact')]"
    CAREER_LINK = "//a[contains(text(), 'Вакансии') or contains(@href, '#specializations')]"

    # Локаторы для секций (для проверки видимости)
    ABOUT_SECTION = "section:has-text('О компании')" # about, [id*='about'],
    SERVICES_SECTION = "section:has-text('Форматы сотрудничества')" # #services, [id*='services'],
    FEEDBACK_SECTION = "section:has-text('Отзывы специалистов')" # #testimonials, [id*='testimonials'],
    CONTACTS_SECTION = "section:has-text('Свяжитесь с нами')" # #contact, [id*='contact'],
    CAREER_SECTION = "section:has-text('Кого мы ищем')" # #specializations, [id*='#specializations'],

    def __init__(self, page):
        super().__init__(page)
        self.navigation_map = {
            "about": (self.ABOUT_LINK, self.ABOUT_SECTION, "#about"),
            "services": (self.SERVICES_LINK, self.SERVICES_SECTION, "#services"),
            "feedback": (self.FEEDBACK_LINK, self.FEEDBACK_SECTION, "#testimonials"),
            "contacts": (self.CONTACTS_LINK, self.CONTACTS_SECTION, "#contact"),
            "career": (self.CAREER_LINK, self.CAREER_SECTION, "#specializations")
        }

    def navigate_to_section(self, section_name: str):
        """Навигация к конкретному разделу"""
        if section_name not in self.navigation_map:
            raise ValueError(f"Раздел '{section_name}' не найден")

        link_selector, _, url_fragment = self.navigation_map[section_name]
        with allure.step(f"Кликнуть на ссылку '{section_name}' в навигационном меню"):
            # Клик по ссылке
            self.click_element(link_selector)

            # Ожидание скролла к секции
            self.page.wait_for_timeout(1000)

            # Проверка URL
        current_url = self.get_current_url()
        expected_url_fragment = url_fragment

        return current_url, expected_url_fragment

    def is_section_displayed(self, section_name: str):
        """Проверка отображения секции"""
        if section_name not in self.navigation_map:
            return False

        _, section_selector, _ = self.navigation_map[section_name]


        # Пробуем разные локаторы для секции
        try:
            # Вариант 1: Проверка по ID
            if section_selector.startswith("#"):
                return self.is_element_visible(section_selector, timeout=3000)

            # Вариант 2: Проверка по тексту в секции
            section_text = section_name.capitalize()
            if section_name == "about":
                section_text = "О компании"
            elif section_name == "services":
                section_text = "Форматы сотрудничества"
            elif section_name == "feedback":
                section_text = "Отзывы специалистов"
            elif section_name == "contacts":
                section_text = "Свяжитесь с нами"
            elif section_name == "career":
                section_text = "Кого мы ищем"

            # Ищем элемент с текстом секции
            text_locator = f"text={section_text}"
            return self.is_element_visible(text_locator, timeout=3000)

        except:
            return False

    def verify_navigation(self, section_name: str):
        """Полная проверка навигации к разделу"""
        # Переход к разделу
        current_url, expected_fragment = self.navigate_to_section(section_name)

        # Проверка URL
        url_check = expected_fragment in current_url

        # Проверка видимости секции
        section_check = self.is_section_displayed(section_name)

        return {
            "section": section_name,
            "current_url": current_url,
            "expected_fragment": expected_fragment,
            "url_correct": url_check,
            "section_visible": section_check,
            "success": url_check and section_check
        }