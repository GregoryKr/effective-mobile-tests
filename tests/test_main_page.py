import pytest
import time
from pages.main_page import MainPage
import allure


class TestMainPageNavigation:
    """Тесты навигации по главной странице"""

    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Настройка перед каждым тестом"""
        self.main_page = MainPage(page)
        self.main_page.navigate()
        yield
        # После теста можно добавить cleanup если нужно

    @pytest.mark.parametrize("section_name", [
        "about",
        "services",
        "feedback",
        "contacts",
        "career"
    ])
    @allure.feature("Навигация")
    @allure.story("Основное меню навигации")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_all_navigation_sections_parametrized(self, section_name):
        """Параметризованный тест для всех разделов"""
        result = self.main_page.verify_navigation(section_name)

        # Проверка URL
        assert result["url_correct"], (
            f"Для раздела '{section_name}': URL не содержит ожидаемый фрагмент. "
            f"Ожидалось: {result['expected_fragment']}, "
            f"Получено: {result['current_url']}"
        )

        # Проверка видимости секции
        assert result["section_visible"], (
            f"Для раздела '{section_name}': секция не отображается на странице"
        )

@pytest.mark.smoke
class TestMainPageFunctionality:
    """Дополнительные тесты функциональности главной страницы"""

    def test_home_page_loads(self, page):
        """Тест загрузки главной страницы"""
        main_page = MainPage(page)
        main_page.navigate()

        current_url = main_page.get_current_url()
        assert current_url == main_page.base_url or current_url.startswith(main_page.base_url), \
            f"Страница не загрузилась правильно. URL: {current_url}"

        # Проверяем, что страница загрузилась (простая проверка по наличию body)
        assert main_page.is_element_visible("body"), "Тело страницы не отображается"

    def test_page_title(self, page):
        """Тест заголовка страницы"""
        main_page = MainPage(page)
        main_page.navigate()

        title = page.title()
        assert title, "Заголовок страницы пустой"
        print(f"Заголовок страницы: {title}")


@pytest.mark.ui
class TestPerformance:

    @pytest.fixture(autouse=True)
    def setup(self, page):
        """Настройка перед каждым тестом"""
        self.main_page = MainPage(page)

    @allure.feature("Производительность")
    @allure.story("Время загрузи страницы")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_page_load_time(self):
        with allure.step("Измеряем время загрузки"):
            start_time = time.time()
            self.main_page.navigate()
            end_time = time.time()

            load_time = end_time - start_time
            allure.attach(f"Время загрузки: {load_time:.2f} секунд", name="page_load_time",
                          attachment_type=allure.attachment_type.TEXT)

            assert load_time < 5.0, f"Страница загружается слишком долго: {load_time:.2f} секунд"

        @pytest.mark.security
        class TestSecurity:

            @pytest.fixture(autouse=True)
            def setup(self, page):
                """Настройка перед каждым тестом"""
                self.main_page = MainPage(page)

            @allure.feature("Безопасность")
            @allure.story("HTTPS")
            @allure.severity(allure.severity_level.CRITICAL)
            def test_https(self):
                self.main_page.navigate()
                with allure.step("Проверяем использование HTTPS"):
                    current_url = self.main_page.get_current_url()
                    assert current_url.startswith("https://"), \
                        f"Сайт не использует HTTPS: {current_url}"

# class TestMainPageFunctionality:
#     """Дополнительные тесты функциональности главной страницы"""
#
#     def test_home_page_loads(self, page):
#         """Тест загрузки главной страницы"""
#         main_page = MainPage(page)
#         main_page.navigate()
#
#         current_url = main_page.get_current_url()
#         assert current_url == main_page.base_url or current_url.startswith(main_page.base_url), \
#             f"Страница не загрузилась правильно. URL: {current_url}"
#
#         # Проверяем, что страница загрузилась (простая проверка по наличию body)
#         assert main_page.is_element_visible("body"), "Тело страницы не отображается"
#
#     def test_page_title(self, page):
#         """Тест заголовка страницы"""
#         main_page = MainPage(page)
#         main_page.navigate()
#
#         title = page.title()
#         assert title, "Заголовок страницы пустой"
#         print(f"Заголовок страницы: {title}")