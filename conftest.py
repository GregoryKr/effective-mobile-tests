import pytest
from playwright.sync_api import Page, BrowserContext, Playwright
import os
import sys
from datetime import datetime
from config import config


@pytest.fixture(scope="session")
def browser_type(request, playwright: Playwright):
    """Фикстура для выбора типа браузера"""
    browser_name = request.config.getoption("--browser")


    browser_map = {
        "chromium": playwright.chromium,
        "firefox": playwright.firefox,
        "webkit": playwright.webkit
    }

    return browser_map[browser_name[0]]


@pytest.fixture(scope="function")
def browser(browser_type):
    """Фикстура для создания браузера"""
    browser = browser_type.launch(
        headless=config.HEADLESS,
        slow_mo=config.SLOW_MO,
        args=['--disable-blink-features=AutomationControlled']
    )

    yield browser

    browser.close()

@pytest.fixture(scope="function")
def page(request, context: BrowserContext):
    """Фикстура для создания новой страницы"""

    # Создаем новую страницу
    page = context.new_page()

    # Настраиваем таймауты
    page.set_default_timeout(15000)
    page.set_default_navigation_timeout(20000)


    # Передаем страницу в тест
    yield page

    # После теста
    test_name = request.node.name
    if request.node.rep_call.failed if hasattr(request.node, 'rep_call') else False:
        # Делаем скриншот при падении теста
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_dir = "screenshots/failures"
            os.makedirs(screenshot_dir, exist_ok=True)
            screenshot_path = f"{screenshot_dir}/{test_name}_{timestamp}.png"
            page.screenshot(path=screenshot_path, full_page=True)
            print(f"\nСкриншот при падении сохранен: {screenshot_path}")
        except Exception as e:
            print(f"Не удалось сохранить скриншот: {e}")

    # Закрываем страницу
    context.close()
    page.close()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Хук для получения результатов теста"""
    outcome = yield
    rep = outcome.get_result()

    # Сохраняем результат в атрибут теста
    setattr(item, f"rep_{rep.when}", rep)


# Создаем директории для отчетов и скриншотов
@pytest.fixture(scope="session", autouse=True)
def create_report_dirs():
    """Создание необходимых директорий"""
    os.makedirs("screenshots/failures", exist_ok=True)
    os.makedirs("reports", exist_ok=True)
    os.makedirs("videos", exist_ok=True)