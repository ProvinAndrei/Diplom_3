from locators.base_locators import BaseLocators
from locators.order_feed_locators import OrderFeedLocators
from pages.base_page import BasePage
import allure
from config import Config
import re

class OrderFeedPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.base_locators = BaseLocators()
        self.order_feed_locators = OrderFeedLocators()
        self.config = Config()

    @allure.step('Открываем страницу "Лента Заказов"')
    def open_order_feed_page(self):
        self.open(self.config.order_feed_url)

    @allure.step('Убедимся, что мы на странице "Лента Заказов"')
    def is_order_feed_page_opened(self):
        assert self.get_current_url() == self.config.order_feed_url, 'Это страница не "Лента Заказов"'

    @allure.step('Тап по кнопке "Конструктор" в шапке веб-приложения')
    def click_designer_btn(self):
        self.click(self.base_locators.CONSTRUCTOR_BTN)

    @allure.step('Тап по кнопке "Личный кабинет" в шапке веб-приложения')
    def click_personal_account_btn(self):
        self.click(self.base_locators.PERSONAL_ACCOUNT_BTN)

    @allure.step('Получить значение счетчика у "Выполнено за все время:"')
    def get_completed_total_order_counter_value(self):
        counter_text = self.get_text(self.order_feed_locators.TOTAL_ORDERS)
        return int(counter_text) if counter_text.isdigit() else 0

    @allure.step('Получить значение счетчика у "Выполнено за сегодня:"')
    def get_completed_today_order_counter_value(self):
        counter_text = self.get_text(self.order_feed_locators.TODAY_ORDERS)
        return int(counter_text) if counter_text.isdigit() else 0

    @allure.step('Получить номера заказов "В работе"')
    def get_orders_in_progress_numbers(self):
        elements = self.find_all_elements(self.order_feed_locators.ORDERS_IN_PROGRESS)
        numbers = []

        for element in elements:
            # Текст вида: "0""326831"
            text = element.text
            found = re.findall(r'\d+', text)

            if found:
                longest = max(found, key=len)
                numbers.append(int(longest))

        return numbers
