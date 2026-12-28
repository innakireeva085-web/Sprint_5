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

# Личный кабинет и навигация
CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
LOGO_BUTTON = (By.XPATH, "//div[contains(@class, 'AppHeader_header__logo')]/a")
LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")

# Конструктор
BUNS_TAB = (By.XPATH, "//span[text()='Булки']")
SAUCES_TAB = (By.XPATH, "//span[text()='Соусы']")
FILLINGS_TAB = (By.XPATH, "//span[text()='Начинки']")

# Активные табы
BUNS_TAB_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc')]//span[text()='Булки']")
SAUCES_TAB_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc')]//span[text()='Соусы']")
FILLINGS_TAB_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc')]//span[text()='Начинки']") 