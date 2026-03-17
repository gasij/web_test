"""
Тесты входа (Login) для Sauce Demo.
Позитивное, негативное и граничное тестирование.
Различные методы поиска элементов: ID, name, CSS, XPath, class.
"""
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config


def _login(driver, username: str, password: str) -> None:
    """Выполняет ввод логина и пароля и нажатие кнопки входа."""
    # Разные локаторы: по id, name, CSS, XPath
    driver.get(config.SAUCEDEMO_URL)
    user_input = driver.find_element(By.ID, "user-name")
    user_input.clear()
    user_input.send_keys(username)
    pass_input = driver.find_element(By.NAME, "password")
    pass_input.clear()
    pass_input.send_keys(password)
    # Кнопка по CSS и по XPath
    driver.find_element(By.CSS_SELECTOR, "input[data-test='login-button']").click()


class TestSauceDemoLoginPositive:
    """Позитивное тестирование входа."""

    def test_login_valid_credentials(self, driver):
        """TC-L01: Вход с валидными учётными данными (standard_user)."""
        _login(driver, config.SAUCEDEMO_STANDARD_USER, config.SAUCEDEMO_PASSWORD)
        wait = WebDriverWait(driver, config.IMPLICIT_WAIT)
        title = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "title"))
        )
        assert title.text == "Products"
        assert "inventory" in driver.current_url


class TestSauceDemoLoginNegative:
    """Негативное тестирование входа."""

    def test_login_wrong_password(self, driver):
        """TC-L02: Неверный пароль — отображается сообщение об ошибке."""
        _login(driver, config.SAUCEDEMO_STANDARD_USER, "wrong_password")
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "Username and password do not match" in error.text

    def test_login_empty_username(self, driver):
        """TC-L03: Пустой логин."""
        _login(driver, "", config.SAUCEDEMO_PASSWORD)
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "Username is required" in error.text

    def test_login_empty_password(self, driver):
        """TC-L04: Пустой пароль."""
        _login(driver, config.SAUCEDEMO_STANDARD_USER, "")
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "Password is required" in error.text

    def test_login_locked_out_user(self, driver):
        """TC-L05: Заблокированный пользователь locked_out_user."""
        _login(driver, config.SAUCEDEMO_LOCKED_USER, config.SAUCEDEMO_PASSWORD)
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "locked out" in error.text.lower()


class TestSauceDemoLoginBoundary:
    """Граничное тестирование входа."""

    def test_login_single_char_username(self, driver):
        """TC-L06: Логин из одного символа (несуществующий пользователь)."""
        _login(driver, "x", config.SAUCEDEMO_PASSWORD)
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "Username and password do not match" in error.text or "do not match" in error.text
