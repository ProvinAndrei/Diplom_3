from selenium.webdriver.common.by import By


class BaseLocators:
    def __init__(self):
        # Кнопки Шапки веб-приложения
        self.CONSTRUCTOR_BTN = (By.XPATH, "//p[text()='Конструктор']")
        self.ORDER_FEED_BTN = (By.XPATH, f"//p[text()='Лента Заказов']")
        self.PERSONAL_ACCOUNT_BTN = (By.XPATH, "//p[text()='Личный Кабинет']")
