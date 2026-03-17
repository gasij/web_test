"""
Тесты для The Internet: работа с iframe, несколькими окнами и cookies.
Демонстрация switch_to.frame(), switch_to.window(), add_cookie/get_cookies.
"""
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config


class TestHerokuappFrames:
    """Работа с iframe (TC-F01)."""

    def test_iframe_edit_text(self, driver):
        """Переход на страницу Frames -> iFrame, ввод текста в редакторе внутри iframe."""
        # Страница с TinyMCE может грузиться долго — увеличиваем таймаут для этого get
        driver.set_page_load_timeout(60)
        driver.get(config.HEROKUAPP_IFRAME)
        driver.set_page_load_timeout(config.PAGE_LOAD_TIMEOUT)
        # Переключение в iframe по id
        iframe = WebDriverWait(driver, config.IMPLICIT_WAIT).until(
            EC.presence_of_element_located((By.ID, "mce_0_ifr"))
        )
        driver.switch_to.frame(iframe)
        editor = driver.find_element(By.ID, "tinymce")
        editor.clear()
        sample_text = "Automated test text in iframe"
        editor.send_keys(sample_text)
        assert sample_text in editor.text
        driver.switch_to.default_content()


class TestHerokuappMultipleWindows:
    """Работа с несколькими окнами (TC-W01)."""

    def test_click_here_opens_new_window(self, driver):
        """Открытие ссылки 'Click Here', проверка заголовка в новом окне."""
        driver.get(config.HEROKUAPP_MULTIPLE_WINDOWS)
        main_window = driver.current_window_handle
        # Поиск ссылки по тексту (XPath) и по tag + text
        link = driver.find_element(By.LINK_TEXT, "Click Here")
        link.click()
        WebDriverWait(driver, config.IMPLICIT_WAIT).until(
            lambda d: len(d.window_handles) == 2
        )
        handles = driver.window_handles
        for h in handles:
            if h != main_window:
                driver.switch_to.window(h)
                break
        heading = WebDriverWait(driver, config.IMPLICIT_WAIT).until(
            EC.visibility_of_element_located((By.TAG_NAME, "h3"))
        )
        assert "New Window" in heading.text
        driver.close()
        driver.switch_to.window(main_window)


class TestHerokuappCookies:
    """Управление cookies (TC-K01)."""

    def test_add_and_get_cookies(self, driver):
        """Добавление cookie и проверка, что он присутствует в get_cookies()."""
        driver.get(config.HEROKUAPP_URL)
        initial_count = len(driver.get_cookies())
        driver.add_cookie({"name": "test_automation_cookie", "value": "test_value_123"})
        cookies = driver.get_cookies()
        names = [c["name"] for c in cookies]
        assert "test_automation_cookie" in names
        cookie = next(c for c in cookies if c["name"] == "test_automation_cookie")
        assert cookie["value"] == "test_value_123"
        assert len(cookies) == initial_count + 1
