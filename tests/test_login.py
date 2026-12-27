from locators import (
    ENTER_ACCOUNT_BUTTON, PERSONAL_ACCOUNT_BUTTON,
    LOGIN_LINK, FORGOT_PASSWORD_LINK
)
from helpers import register_user, login_user
from urls import BASE_URL, REGISTER_URL, LOGIN_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:

    def test_login_from_main_page(self, driver):
        """Вход по кнопке «Войти в аккаунт» на главной"""
        email, password = register_user(driver)
        driver.get(BASE_URL)
        driver.find_element(*ENTER_ACCOUNT_BUTTON).click()
        login_user(driver, email, password)
        WebDriverWait(driver, 5).until(EC.url_contains(BASE_URL))
        assert "/login" not in driver.current_url

    def test_login_from_personal_account(self, driver):
        """Вход через кнопку «Личный кабинет»"""
        email, password = register_user(driver)
        driver.get(BASE_URL)
        driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
        login_user(driver, email, password)
        WebDriverWait(driver, 5).until(EC.url_contains(BASE_URL))
        assert "/login" not in driver.current_url

    def test_login_from_register_form(self, driver):
        """Вход через кнопку в форме регистрации"""
        email, password = register_user(driver)
        driver.get(REGISTER_URL)
        driver.find_element(*LOGIN_LINK).click()
        login_user(driver, email, password)
        WebDriverWait(driver, 5).until(EC.url_contains(BASE_URL))
        assert "/login" not in driver.current_url

    def test_login_from_forgot_password_form(self, driver):
        """Вход через кнопку в форме восстановления пароля"""
        email, password = register_user(driver)
        driver.get(LOGIN_URL)
        driver.find_element(*FORGOT_PASSWORD_LINK).click()
        driver.back()
        login_user(driver, email, password)
        assert "/login" not in driver.current_url