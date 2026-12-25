from locators import NAME_FIELD, EMAIL_FIELD, PASSWORD_FIELD, REGISTER_BUTTON
from conftest import generate_email, generate_password
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_successful_registration(driver):
    driver.get("https://stellarburgers.education-services.ru/register")
    email = generate_email()
    password = generate_password()

    driver.find_element(*NAME_FIELD).send_keys("Тест")
    driver.find_element(*EMAIL_FIELD).send_keys(email)
    driver.find_element(*PASSWORD_FIELD).send_keys(password)
    driver.find_element(*REGISTER_BUTTON).click()

    WebDriverWait(driver, 5).until(EC.url_changes(driver.current_url))

    assert "/login" in driver.current_url or "/register" not in driver.current_url 



def test_registration_with_short_password(driver):
    driver.get("https://stellarburgers.education-services.ru/register")
    email = generate_email()
    password = "12345"  # 5 символов, меньше 6

    driver.find_element(*NAME_FIELD).send_keys("Тест")
    driver.find_element(*EMAIL_FIELD).send_keys(email)
    driver.find_element(*PASSWORD_FIELD).send_keys(password)
    driver.find_element(*REGISTER_BUTTON).click() 

    assert "/register" in driver.current_url
