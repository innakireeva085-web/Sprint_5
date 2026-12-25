import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import random
import string
 

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def generate_email():
    """Генерирует уникальный email вида test_xxxx@yandex.ru"""
    random_part = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    return f"test_{random_part}@yandex.ru"


def generate_password(length=8):
    """Генерирует пароль из букв и цифр"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length)) 