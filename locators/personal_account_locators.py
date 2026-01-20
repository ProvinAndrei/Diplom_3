from selenium.webdriver.common.by import By


class PersonalAccountLocators:
    def __init__(self):
        self.EMAIL_INPUT = (By.NAME, "name")
        self.PASSWORD_INPUT = (By.XPATH, "//input[@type='password']")

        # Кнопка "Войти"
        self.LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
