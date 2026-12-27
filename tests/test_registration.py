from locators import NAME_FIELD, EMAIL_FIELD, PASSWORD_FIELD, REGISTER_BUTTON
from helpers import generate_email, generate_password
from urls import REGISTER_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestRegistration:

    def test_successful_registration(self, driver):
        """Успешная регистрация: после заполнения формы происходит переход на страницу входа"""
        driver.get(REGISTER_URL)
        email = generate_email()
        password = generate_password()

        driver.find_element(*NAME_FIELD).send_keys("Тест")
        driver.find_element(*EMAIL_FIELD).send_keys(email)
        driver.find_element(*PASSWORD_FIELD).send_keys(password)
        driver.find_element(*REGISTER_BUTTON).click()

        WebDriverWait(driver, 5).until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

    def test_registration_with_short_password(self, driver):
        """Регистрация с паролем короче 6 символов: остаёмся на странице регистрации"""
        driver.get(REGISTER_URL)
        email = generate_email()
        password = "12345"

        driver.find_element(*NAME_FIELD).send_keys("Тест")
        driver.find_element(*EMAIL_FIELD).send_keys(email)
        driver.find_element(*PASSWORD_FIELD).send_keys(password)
        driver.find_element(*REGISTER_BUTTON).click()

        assert "/register" in driver.current_url  