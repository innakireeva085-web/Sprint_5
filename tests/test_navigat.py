from locators import (
    ENTER_ACCOUNT_BUTTON, PERSONAL_ACCOUNT_BUTTON,
    LOGIN_EMAIL_FIELD, LOGIN_PASSWORD_FIELD, LOGIN_BUTTON
)
from conftest import generate_email, generate_password
import time


def register_and_login(driver):
    driver.get("https://stellarburgers.education-services.ru/register")
    email = generate_email()
    password = generate_password()
    driver.find_element("xpath", "//label[text()='Имя']/following-sibling::input").send_keys("Тест")
    driver.find_element("xpath", "//label[text()='Email']/following-sibling::input").send_keys(email)
    driver.find_element("xpath", "//input[@type='password']").send_keys(password)
    driver.find_element("xpath", "//button[text()='Зарегистрироваться']").click()
    time.sleep(2)
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*ENTER_ACCOUNT_BUTTON).click()
    driver.find_element(*LOGIN_EMAIL_FIELD).send_keys(email)
    driver.find_element(*LOGIN_PASSWORD_FIELD).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    time.sleep(2)


def test_go_to_personal_account(driver):
    register_and_login(driver)
    driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
    time.sleep(1)
    assert "/account/profile" in driver.current_url


def test_go_to_constructor_from_account(driver):
    register_and_login(driver)
    driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
    time.sleep(1)
    driver.find_element("xpath", "//p[text()='Конструктор']").click()
    time.sleep(1)
    assert "/account/profile" not in driver.current_url


def test_go_to_constructor_by_logo(driver):
    register_and_login(driver)
    driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
    time.sleep(1)
    driver.find_element("xpath", "//div[contains(@class, 'AppHeader_header__logo')]/a").click()
    time.sleep(1)
    assert "/account/profile" not in driver.current_url


def test_logout(driver):
    register_and_login(driver) 
    driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
    time.sleep(1)
    driver.find_element("xpath", "//button[text()='Выход']").click()
    time.sleep(1)
    assert "/login" in driver.current_url