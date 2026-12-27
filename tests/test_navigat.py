from locators import (
    PERSONAL_ACCOUNT_BUTTON, CONSTRUCTOR_BUTTON, LOGO_BUTTON, LOGOUT_BUTTON
)
from helpers import register_user, login_user
from urls import BASE_URL, LOGIN_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestNavigation:

    def test_go_to_personal_account(self, driver):
        """Переход в личный кабинет по клику на «Личный кабинет»"""
        email, password = register_user(driver)
        driver.get(LOGIN_URL)
        login_user(driver, email, password)
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_contains("/account/profile"))
        assert "/account/profile" in driver.current_url

    def test_go_to_constructor_from_account(self, driver):
        """Переход из личного кабинета в конструктор по клику на «Конструктор»"""
        email, password = register_user(driver)
        driver.get(LOGIN_URL)
        login_user(driver, email, password)
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_contains("/account/profile"))
        driver.find_element(*CONSTRUCTOR_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(BASE_URL))
        assert "/account/profile" not in driver.current_url

    def test_go_to_constructor_by_logo(self, driver):
        """Переход из личного кабинета в конструктор по клику на логотип"""
        email, password = register_user(driver)
        driver.get(LOGIN_URL)
        login_user(driver, email, password)
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_contains("/account/profile"))
        driver.find_element(*LOGO_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_to_be(BASE_URL))
        assert "/account/profile" not in driver.current_url

    def test_logout(self, driver):
        """Выход из аккаунта по кнопке «Выход» в личном кабинете"""
        email, password = register_user(driver)
        driver.get(LOGIN_URL)
        login_user(driver, email, password)
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_contains("/account/profile"))
        driver.find_element(*LOGOUT_BUTTON).click()
        WebDriverWait(driver, 5).until(EC.url_contains("/login"))
        assert "/login" in driver.current_url