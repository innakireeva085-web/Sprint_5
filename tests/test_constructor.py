from locators import (
    BUNS_TAB, SAUCES_TAB, FILLINGS_TAB,
    BUNS_TAB_ACTIVE, SAUCES_TAB_ACTIVE, FILLINGS_TAB_ACTIVE
)
from urls import BASE_URL
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestConstructor:

    def test_constructor_buns(self, driver):
        """Переход к разделу «Булки» в конструкторе"""
        driver.get(BASE_URL)
        element = driver.find_element(*BUNS_TAB)
        driver.execute_script("arguments[0].click();", element)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(BUNS_TAB_ACTIVE))
        assert driver.find_element(*BUNS_TAB_ACTIVE).is_displayed()

    def test_constructor_sauces(self, driver):
        """Переход к разделу «Соусы» в конструкторе"""
        driver.get(BASE_URL)
        driver.find_element(*SAUCES_TAB).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(SAUCES_TAB_ACTIVE))
        assert driver.find_element(*SAUCES_TAB_ACTIVE).is_displayed()

    def test_constructor_fillings(self, driver):
        """Переход к разделу «Начинки» в конструкторе"""
        driver.get(BASE_URL)
        driver.find_element(*FILLINGS_TAB).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(FILLINGS_TAB_ACTIVE))
        assert driver.find_element(*FILLINGS_TAB_ACTIVE).is_displayed()