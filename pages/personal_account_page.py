from locators.base_locators import BaseLocators
from pages.base_page import BasePage
from locators.personal_account_locators import PersonalAccountLocators
import allure
from config import Config

class PersonalAccountPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.base_locators = BaseLocators()
        self.personal_account_locators = PersonalAccountLocators()
        self.config = Config()

    @allure.step('Открываем страницу "Авторизация"')
    def open_login_page(self):
        self.open(self.config.login_url)

    @allure.step('Тап по кнопке "Конструктор" в шапке веб-приложения')
    def click_designer_btn(self):
        self.click(self.base_locators.CONSTRUCTOR_BTN)

    @allure.step('Ввести email: {email}')
    def enter_email(self, email):
        self.send_keys(self.personal_account_locators.EMAIL_INPUT, email)

    @allure.step('Ввести пароль')
    def enter_password(self, password):
        self.send_keys(self.personal_account_locators.PASSWORD_INPUT, password)

    @allure.step('Нажать кнопку "Войти"')
    def click_login_button(self):
        self.click(self.personal_account_locators.LOGIN_BUTTON)

    @allure.step('Выполнить авторизацию')
    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login_button()

    @allure.step('Проверить успешную авторизацию')
    def is_login_successful(self):
        return self.config.base_url in self.get_current_url()
