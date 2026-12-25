def test_constructor_buns(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    element = driver.find_element("xpath", "//span[text()='Булки']")
    driver.execute_script("arguments[0].click();", element)
    assert element.is_displayed()

 
def test_constructor_sauces(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element("xpath", "//span[text()='Соусы']").click()
    assert driver.find_element("xpath", "//span[text()='Соусы']").is_displayed()


def test_constructor_fillings(driver):
    driver.get("https://stellarburgers.education-services.ru/")
    driver.find_element("xpath", "//span[text()='Начинки']").click()
    assert driver.find_element("xpath", "//span[text()='Начинки']").is_displayed()