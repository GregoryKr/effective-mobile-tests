# We use the official Python image with arm64 support (for Apple Silicon M3).
FROM python:3.10-slim

# metadata
LABEL maintainer="Gregory"
LABEL description="Effective Mobile UI Tests for Mac M3"
LABEL version="1.0.0"

# set the working directory.
WORKDIR /app

# 1. INSTALL SYSTEM DEPENDENCIES FOR M3
# Optimized for Apple Silicon (arm64)
RUN apt-get update && apt-get install -y \
    # Базовые утилиты
    curl \
    wget \
    gnupg2 \
    ca-certificates \
    # Dependencies for Playwright on arm64
    libnss3 \
    libnspr4 \
    libatk1.0-0 \
    libatk-bridge2.0-0 \
    libcups2 \
    libdrm2 \
    libdbus-1-3 \
    libxkbcommon0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxrandr2 \
    libgbm1 \
    libasound2 \
    libpangocairo-1.0-0 \
    libpango-1.0-0 \
    libcairo2 \
    # Fonts (important for screenshots)
    fonts-liberation \
    fonts-ipafont-gothic \
    fonts-wqy-zenhei \
    # Virtual X11 server for headless mode
    xvfb \
    # Clean cache to reduce image size
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* /tmp/* /var/tmp/*

# 2. COPY AND INSTALL PYTHON DEPENDENCIES
# Copy requirements.txt first for caching optimization
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# 3. INSTALLING PLAYWRIGHT AND BROWSERS FOR ARM64
# Install browsers with arm64-specific dependencies
RUN playwright install chromium --with-deps

# Verify architecture and installation
RUN echo "🍎 Архитектура системы: $(uname -m)" && \
    echo "🐍 Python версия: $(python --version)" && \
    echo "🎭 Playwright версия: $(playwright --version)" && \
    echo "📦 Установленные браузеры:" && \
    ls -la /root/.cache/ms-playwright/ 2>/dev/null || echo "Браузеры установлены"

# 4. COPY PROJECT SOURCE CODE
# Copy all project files
COPY . .

# 5. CREATE RESULT DIRECTORIES
# Create all required directories
RUN mkdir -p \
    tests/allure-results \
    tests/reports \
    tests/screenshots \
    tests/videos \
    screenshots/failures \
    allure-results

# 6. ENVIRONMENT VARIABLES
# Configuration for Docker operation (always headless)
ENV PYTHONUNBUFFERED=1 \
    # Путь к браузерам Playwright
    PLAYWRIGHT_BROWSERS_PATH=/root/.cache/ms-playwright \
    # Директории для результатов
    ALLURE_RESULTS_DIR=/app/allure-results \
    TEST_RESULTS_DIR=/app/tests/reports \
    SCREENSHOTS_DIR=/app/screenshots \
    # Virtual display for headless mode
    DISPLAY=:99 \
    XVFB_WHD=1920x1080x24 \
    # В Docker ВСЕГДА используем headless режим
    PLAYWRIGHT_HEADLESS=true \
    # Increase timeouts for stability
    PLAYWRIGHT_TIMEOUT=45000 \
    PYTEST_TIMEOUT=300

# 7. TEST RUN COMMAND
# Use headless mode with virtual X11 server in Docker
CMD ["sh", "-c", \
    "echo '🚀 Запуск тестов на $(uname -m) архитектуре' && \
     echo '📊 Результаты будут сохранены в: allure-results/' && \
     xvfb-run --auto-servernum --server-args=\"-screen 0 ${XVFB_WHD} -ac +extension RANDR\" \
     pytest tests/ \
     --browser chromium \
     --alluredir=${ALLURE_RESULTS_DIR} \
     -v \
     --tb=short \
     --color=yes \
     --strict-markers"]