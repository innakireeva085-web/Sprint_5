from locators import (
    ENTER_ACCOUNT_BUTTON, PERSONAL_ACCOUNT_BUTTON,
    LOGIN_EMAIL_FIELD, LOGIN_PASSWORD_FIELD, LOGIN_BUTTON,
    LOGIN_LINK, REGISTER_LINK, FORGOT_PASSWORD_LINK
)
from conftest import generate_email, generate_password
import time


def register_user(driver):
    driver.get("https://stellarburgers.education-services.ru/register")
    email = generate_email()
    password = generate_password()
    driver.find_element("xpath", "//label[text()='Имя']/following-sibling::input").send_keys("Тест")
    driver.find_element("xpath", "//label[text()='Email']/following-sibling::input").send_keys(email)
    driver.find_element("xpath", "//input[@type='password']").send_keys(password)
    driver.find_element("xpath", "//button[text()='Зарегистрироваться']").click()
    time.sleep(2)
    return email, password


def login(driver, email, password):
    driver.find_element(*LOGIN_EMAIL_FIELD).send_keys(email)
    driver.find_element(*LOGIN_PASSWORD_FIELD).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    time.sleep(2)


def test_login_from_main_page(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    email, password = register_user(driver)
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*ENTER_ACCOUNT_BUTTON).click()
    login(driver, email, password)
    assert "/login" not in driver.current_url


def test_login_from_personal_account(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    email, password = register_user(driver)
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element(*PERSONAL_ACCOUNT_BUTTON).click()
    login(driver, email, password)
    assert "/login" not in driver.current_url


def test_login_from_register_form(driver):
    driver.get("https://stellarburgers.education-services.ru/register")
    email, password = register_user(driver)
    driver.get("https://stellarburgers.education-services.ru/register")
    driver.find_element(*LOGIN_LINK).click()
    login(driver, email, password)
    assert "/login" not in driver.current_url


def test_login_from_forgot_password_form(driver):
    driver.get("https://stellarburgers.education-services.ru/login")
    email, password = register_user(driver)
    driver.get("https://stellarburgers.education-services.ru/login")
    driver.find_element(*FORGOT_PASSWORD_LINK).click()
    driver.back()
    login(driver, email, password)
    assert "/login" not in driver.current_url 