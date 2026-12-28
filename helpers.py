import random
import string
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import (
    NAME_FIELD, EMAIL_FIELD, PASSWORD_FIELD, REGISTER_BUTTON,
    LOGIN_EMAIL_FIELD, LOGIN_PASSWORD_FIELD, LOGIN_BUTTON
)
from urls import REGISTER_URL, BASE_URL


def generate_email():
    """Генерирует уникальный email"""
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{random_part}@yandex.ru"


def generate_password(length=8):
    """Генерирует пароль из букв и цифр"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))


def register_user(driver):
    """Регистрирует нового пользователя и возвращает email и пароль"""
    driver.get(REGISTER_URL)
    email = generate_email()
    password = generate_password()

    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(NAME_FIELD)).send_keys("Тест")
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(EMAIL_FIELD)).send_keys(email)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(PASSWORD_FIELD)).send_keys(password)
    driver.find_element(*REGISTER_BUTTON).click()

    WebDriverWait(driver, 5).until(EC.url_contains("/login"))
    return email, password


def login_user(driver, email, password):
    """Выполняет вход пользователя через форму логина"""
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_EMAIL_FIELD)).send_keys(email)
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located(LOGIN_PASSWORD_FIELD)).send_keys(password)
    driver.find_element(*LOGIN_BUTTON).click()
    WebDriverWait(driver, 5).until_not(EC.url_contains("/login"))   