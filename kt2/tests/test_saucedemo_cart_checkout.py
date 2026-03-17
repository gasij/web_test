"""
Тесты корзины и оформления заказа (Checkout) для Sauce Demo.
Позитивное, негативное и граничное тестирование.
"""
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import config


def _login_standard(driver):
    """Вход под standard_user для сценариев с корзиной и заказом."""
    driver.get(config.SAUCEDEMO_URL)
    driver.find_element(By.ID, "user-name").send_keys(config.SAUCEDEMO_STANDARD_USER)
    driver.find_element(By.NAME, "password").send_keys(config.SAUCEDEMO_PASSWORD)
    driver.find_element(By.CSS_SELECTOR, "input[data-test='login-button']").click()
    WebDriverWait(driver, config.IMPLICIT_WAIT).until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
    )


class TestSauceDemoCart:
    """Тесты корзины."""

    def test_add_one_item_to_cart(self, driver):
        """TC-C01: Добавление одного товара в корзину."""
        _login_standard(driver)
        # Кнопка "Add to cart" по data-test и по XPath
        add_btn = driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-backpack']")
        add_btn.click()
        badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        assert badge.text == "1"

    def test_add_multiple_items(self, driver):
        """TC-C02: Добавление нескольких товаров — счётчик корзины корректен."""
        _login_standard(driver)
        driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-backpack']").click()
        driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-bike-light']").click()
        badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        assert badge.text == "2"

    def test_remove_item_from_cart(self, driver):
        """TC-C03: Удаление товара из корзины."""
        _login_standard(driver)
        driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-backpack']").click()
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        driver.find_element(By.XPATH, "//button[@data-test='remove-sauce-labs-backpack']").click()
        badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        assert len(badges) == 0


class TestSauceDemoCheckout:
    """Тесты оформления заказа."""

    def test_checkout_success_with_valid_data(self, driver):
        """TC-O01: Успешное оформление заказа с валидными данными."""
        _login_standard(driver)
        driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-backpack']").click()
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        driver.find_element(By.XPATH, "//button[@data-test='checkout']").click()
        # Заполнение формы: By.ID и By.NAME
        driver.find_element(By.ID, "first-name").send_keys("Ivan")
        driver.find_element(By.ID, "last-name").send_keys("Ivanov")
        driver.find_element(By.ID, "postal-code").send_keys("123456")
        driver.find_element(By.XPATH, "//input[@data-test='continue']").click()
        driver.find_element(By.XPATH, "//button[@data-test='finish']").click()
        complete = WebDriverWait(driver, config.IMPLICIT_WAIT).until(
            EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))
        )
        assert "Thank you for your order!" in complete.text

    def test_checkout_empty_first_name(self, driver):
        """TC-O02: Пустое поле First Name — ошибка валидации."""
        _login_standard(driver)
        driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-backpack']").click()
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        driver.find_element(By.XPATH, "//button[@data-test='checkout']").click()
        driver.find_element(By.ID, "last-name").send_keys("Ivanov")
        driver.find_element(By.ID, "postal-code").send_keys("123456")
        driver.find_element(By.XPATH, "//input[@data-test='continue']").click()
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "First Name is required" in error.text

    def test_checkout_empty_postal_code(self, driver):
        """TC-O03: Пустое поле Postal Code."""
        _login_standard(driver)
        driver.find_element(By.XPATH, "//button[@data-test='add-to-cart-sauce-labs-backpack']").click()
        driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
        driver.find_element(By.XPATH, "//button[@data-test='checkout']").click()
        driver.find_element(By.ID, "first-name").send_keys("Ivan")
        driver.find_element(By.ID, "last-name").send_keys("Ivanov")
        driver.find_element(By.XPATH, "//input[@data-test='continue']").click()
        error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")
        assert "Postal Code is required" in error.text
