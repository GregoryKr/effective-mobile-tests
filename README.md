Effective Mobile Test Automation

https://img.shields.io/badge/Python-3.10-blue
https://img.shields.io/badge/Playwright-1.40-green
https://img.shields.io/badge/Pytest-7.4-yellow
https://img.shields.io/badge/Allure-2.13-red
https://img.shields.io/badge/macOS-supported-success
https://img.shields.io/badge/Page_Object_Pattern-%E2%9C%93-brightgreen

Профессиональная система автоматизированного тестирования UI для сайта effective-mobile.ru. Проект реализует современный подход к тестированию с использованием Playwright, Pytest и паттерна Page Object.

📋 Оглавление

✨ Особенности
📁 Структура проекта
🚀 Быстрый старт
⚙️ Конфигурация
🧪 Запуск тестов
🔧 Page Object Model
📊 Отчеты
🐛 Отладка
🔧 Docker


✨ Особенности
✅ Автоматизация навигации по основным разделам сайта
✅ Page Object Pattern для чистого и поддерживаемого кода
✅ Централизованная конфигурация через класс Config
✅ Автоматические скриншоты при падениях тестов
✅ Allure отчеты с детализацией шагов
✅ Оптимизация для macOS (включая Apple Silicon M1/M2/M3)
✅ Гибкие локаторы с поддержкой XPath и CSS


📁 Структура проекта

text
effective-mobile-tests/
├── 📂 config/                         # Конфигурация проекта
│   ├── __init__.py                    # Инициализация конфигурации
│   └── config.py                      # Класс Config с настройками
│
├── 📂 pages/                          # Page Object Model
│   ├── base_page.py                   # Базовый класс страницы
│   └── main_page.py                   # Главная страница сайта
│
├── 📂 tests/                          # Тестовые сценарии
│   ├── test_main_page.py              # Основные UI тесты
│   ├── 📂 allure-results/             # Результаты для Allure
│   ├── 📂 reports/                    # HTML отчеты
│   ├── 📂 screenshots/                # Скриншоты тестов
│   └── 📂 videos/                     # Видеозаписи тестов
│
├── 📂 utils/                          # Вспомогательные утилиты
│   └── helpers.py                     # Хелпер-функции и репортер
│
├── 📂 screenshots/                    # Скриншоты (общая папка)
│   └── 📂 failures/                   # Скриншоты падений тестов
│
├── 📄 pytest.ini                      # Конфигурация pytest
├── 📄 requirements.txt                # Зависимости Python
├── 📄 .env                            # Переменные окружения
├── 📄 conftest.py                     # Фикстуры pytest
├── 📄 Dockerfile                      # Основной файл сборки
├── 📄 docker-compose.yml              # Конфигурация сервисов
└── 📄 README.md                       # Описание
🚀 Быстрый старт

Предварительные требования
Python 3.10 или выше
pip (менеджер пакетов Python)
Установка на macOS

bash
# 1. Клонировать репозиторий
git clone <repository-url>
cd effective-mobile-tests

# 2. Создать виртуальное окружение
python3 -m venv venv
source venv/bin/activate

# 3. Установить зависимости
pip install -r requirements.txt

# 4. Установить браузеры Playwright
playwright install chromium

# 5. Создать файл .env из шаблона
cp .env.env

# 6. Запустить тесты
pytest tests/ --browser chromium --headed --alluredir=allure-results
⚙️ Конфигурация

Централизованная конфигурация

Проект использует класс Config для управления всеми настройками:

python
from config import config

# Использование конфигурации
print(config.BASE_URL)           # https://www.effective-mobile.ru
print(config.HEADLESS)           # False (по умолчанию)
print(config.TIMEOUT)            # 30000 мс
Основные настройки:

Настройка	Описание	По умолчанию
BASE_URL	Базовый URL сайта	https://effective-mobile.ru
HEADLESS	Режим c браузером	False
SLOW_MO	Замедление действий (мс)	100
TIMEOUT	Таймаут ожидания (мс)	30000
SCREENSHOTS_DIR	Директория для скриншотов	screenshots
URL для проверки:
python
# Автоматически генерируются на основе BASE_URL
config.ABOUT_URL       # https://effective-mobile.ru/#about
config.CONTACTS_URL    # https://effective-mobile.ru/#contact
config.SERVICES_URL    # https://effective-mobile.ru/#services
config.FEEDBACK_URL   # https://effective-mobile.ru/#testimonials
config.VACANCIES_URL   # https://effective-mobile.ru/#specializations
Настройка через .env файл

Создайте файл .env в корне проекта:

bash
# Настройки тестов
SLOW_MO=200
TIMEOUT=30000
HEADLESS=false
SCREENSHOTS_DIR=screenshots

# Настройки для отладки (раскомментировать при необходимости)
# HEADLESS=false
# SLOW_MO=1000
🧪 Запуск тестов

Через скрипт (рекомендуется для macOS)

bash

# Запуск с видимым браузером (в том числе для отладки)
pytest tests/ --browser chromium --headed --alluredir=allure-results

# Запуск с другим браузером
pytest tests/ --browser firefox --headed --alluredir=allure-results -v


Прямой запуск через pytest

# Headed режим (с видимым браузером)
pytest tests/ --browser chromium --headed --alluredir=allure-results

# С замедлением для отладки
pytest tests/ --browser chromium --headed --slowmo 1000

Параметры запуска
--browser	Браузер для тестов	chromium, firefox, webkit
--headed	Видимый режим браузера	--headed
--headless	Невидимый режим	--headless
--slowmo	Замедление действий (мс)	--slowmo 1000
--alluredir	Директория для Allure	--alluredir=allure-results
-v	Подробный вывод	-v
-k	Фильтр по имени теста	-k "navigation"
🔧 Page Object Model

BasePage - базовый класс
from pages.base_page import BasePage

page = BasePage(browser_page)
page.navigate()                    # Переход на главную страницу
page.click_element("#selector")    # Клик по элементу
page.take_screenshot("test")       # Создание скриншота
page.is_element_visible("#elem")   # Проверка видимости элемента
MainPage - главная страница сайта


from pages.main_page import MainPage
main_page = MainPage(browser_page)

# Навигация к разделу
main_page.navigate_to_section("about")

# Полная проверка навигации
result = main_page.verify_navigation("services")
print(result["success"])           # True/False
print(result["current_url"])       # Текущий URL
print(result["section_visible"])   # Видимость секции

# Проверка отображения секции
is_displayed = main_page.is_section_displayed("contacts")
Поддерживаемые разделы:

about - "О компании"
services - "Услуги"
feedback - "Отзывы"
contacts - "Контакты"
career - "Вакансии"
📊 Отчеты

Allure отчеты
bash
# 1. Запустить тесты с сохранением результатов
 pytest tests/ --browser chromium --headed --alluredir=allure-results
При падении тестов автоматически создаются скриншоты, которые сохраняются в:
screenshots/failures/ - для детального анализа проблем
JSON отчеты

Проект включает утилиту для генерации JSON отчетов:

from utils.helpers import TestReporter

# Генерация отчета
test_results = [
    {"name": "test_about", "status": "passed", "duration": 2.5},
    {"name": "test_services", "status": "failed", "error": "Element not found"}
]
TestReporter.generate_json_report(test_results)
TestReporter.print_test_summary(test_results)

🐛 Отладка
Визуальная отладка
bash
pytest tests/ --browser chromium --headed --slowmo 2000
Пауза во время выполнения

# В коде теста можно добавить паузу для отладки
import time
time.sleep(5)  # Пауза 5 секунд


Docker 

Установка и запуск
# 1. Клонировать проект (если еще не клонирован)
git clone <repository-url>
cd effective-mobile-tests # перейти в директорию проекта

# 2. Собрать Docker образ
docker build -t effective-mobile-tests .

# 3. Запустить тесты
docker run --rm effective-mobile-tests


Монтируемые директории:
allure-results/ → /app/allure-results (Allure отчеты)
tests/reports/ → /app/tests/reports (HTML отчеты)
tests/screenshots/ → /app/tests/screenshots (скриншоты тестов)
screenshots/ → /app/screenshots (общие скриншоты)
Переменные окружения

Docker контейнер использует следующие переменные окружения:
PYTHONUNBUFFERED	Небуферизованный вывод Python	1
PLAYWRIGHT_BROWSERS_PATH	Путь к браузерам Playwright	/root/.cache/ms-playwright
PLAYWRIGHT_HEADLESS	Headless режим браузера	true (всегда в Docker)
DISPLAY	Виртуальный дисплей X11	:99
XVFB_WHD	Разрешение виртуального экрана	1920x1080x24
ALLURE_RESULTS_DIR	Директория для Allure результатов	/app/allure-results
CHROMIUM_FLAGS	Флаги для стабильности Chromium	См. docker-compose.yml

Проект разработан для автоматизации тестирования effective-mobile.ru с использованием современных практик тестирования.
