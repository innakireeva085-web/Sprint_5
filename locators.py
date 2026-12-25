from selenium.webdriver.common.by import By

# Главная страница
ENTER_ACCOUNT_BUTTON = (By.XPATH, "//button[text()='Войти в аккаунт']")
PERSONAL_ACCOUNT_BUTTON = (By.LINK_TEXT, "Личный Кабинет")

# Форма регистрации
NAME_FIELD = (By.XPATH, "//label[text()='Имя']/following-sibling::input")
EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")
PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")
LOGIN_LINK = (By.XPATH, "//a[text()='Войти']")

# Страница входа
LOGIN_EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")
LOGIN_PASSWORD_FIELD = (By.XPATH, "//input[@type='password']")
LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
REGISTER_LINK = (By.XPATH, "//a[text()='Зарегистрироваться']")
FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")