"""
Pytest fixtures: настройка WebDriver и общие ресурсы.
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.core.driver_cache import DriverCacheManager

import config

# Кэш драйверов в каталоге проекта (чтобы не писать в ~/.wdm)
_project_root = os.path.dirname(os.path.abspath(__file__))
_driver_cache = DriverCacheManager(root_dir=_project_root, valid_range=30)


@pytest.fixture(scope="function")
def driver():
    """Создаёт экземпляр Chrome WebDriver с общими настройками."""
    options = Options()
    # Путь к Chrome на macOS (если не в PATH)
    import platform
    if platform.system() == "Darwin":
        for path in (
            "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
            "/Applications/Chromium.app/Contents/MacOS/Chromium",
        ):
            if os.path.isfile(path):
                options.binary_location = path
                break
    # Уберите комментарий со следующей строки, чтобы запускать Chrome с видимым окном (для отладки)
    # options.add_argument("--start-maximized")
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-setuid-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-software-rasterizer")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--remote-debugging-port=0")
    # eager = ждём DOMContentLoaded, не полную загрузку — меньше таймаутов на медленных страницах
    options.page_load_strategy = "eager"
    service = Service(ChromeDriverManager(cache_manager=_driver_cache).install())
    browser = webdriver.Chrome(service=service, options=options)
    browser.implicitly_wait(config.IMPLICIT_WAIT)
    browser.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
    yield browser
    browser.quit()
