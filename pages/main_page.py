from locators.base_locators import BaseLocators
from pages.base_page import BasePage
from locators.main_locators import MainLocators
import allure
from config import Config
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException


class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.base_locators = BaseLocators()
        self.main_locators = MainLocators()
        self.config = Config()

    def _ingredients_modal_window_elements(self):
        return [
            self.main_locators.MODAL_TITLE,
            self.main_locators.MODAL_CLOSE_BUTTON,
            self.main_locators.MODAL_CALORIES,
            self.main_locators.MODAL_PROTEINS,
            self.main_locators.MODAL_FAT,
            self.main_locators.MODAL_CARBS
        ]

    @allure.step('Открываем страницу "Главная"')
    def open_main_page(self):
        self.open(self.config.base_url)

    @allure.step('Убедимся, что мы на странице "Главная"')
    def is_main_page_opened(self):
        assert self.get_current_url() == self.config.base_url, 'Это страница не "Главная"'

    @allure.step('Убедимся, что открыта главная страница по локатору')
    def is_main_page_opened_one_locator(self):
        self.find(self.main_locators.HEADER_MAIN_PAGE)

    @allure.step('Тап по кнопке "Конструктор" в шапке веб-приложения')
    def click_designer_btn(self):
        self.click(self.base_locators.CONSTRUCTOR_BTN)

    @allure.step('Тап по кнопке "Лента Заказов" в шапке веб-приложения')
    def click_order_feed_btn(self):
        self.click(self.base_locators.ORDER_FEED_BTN)

    @allure.step('Тап по кнопке "Личный кабинет" в шапке веб-приложения')
    def click_personal_account_btn(self):
        self.click(self.base_locators.PERSONAL_ACCOUNT_BTN)

    # Ингредиенты
    @allure.step('Тап по первому ингредиенту "Флюоресцентная булка R2-D3"')
    def click_first_bun_ingredient(self):
        self.click(self.main_locators.INGREDIENT_FLUORESCENT_BUN)

    @allure.step('Закрываем модальное окно "Детали ингредиента"')
    def click_close_btn_ingredient_modal_window(self):
        self.click(self.main_locators.MODAL_CLOSE_BUTTON)

    @allure.step('Проверяем, что на странице есть модальное окно "Детали ингредиента"')
    def assert_ingredients_modal_window_elements(self):
        assert self.are_elements_displayed(self._ingredients_modal_window_elements()), f'Не все элементы в модальном окне "Детали ингредиента" присутствуют'

    @allure.step('Проверяем, что на странице закрылось модальное окно "Детали ингредиента"')
    def not_assert_ingredients_modal_window_element(self):
        assert self.wait_until_element_disappears(self.main_locators.MODAL_TITLE), f'Модальное окно "Детали ингредиента" не закрылось'

    @allure.step('Получить значение счетчика у флюоресцентной булки')
    def get_fluorescent_bun_counter_value(self):
        counter_text = self.get_text(self.main_locators.FLUORESCENT_BUN_COUNTER)
        return int(counter_text) if counter_text.isdigit() else 0

    @allure.step('Перетащить флюоресцентную булку в конструктор')
    def drag_fluorescent_bun_to_constructor(self):
        self.drag_and_drop(
            self.main_locators.INGREDIENT_FLUORESCENT_BUN,
            self.main_locators.CONSTRUCTOR_AREA
        )

    @allure.step('Тап по кнопке "Оформить заказ"')
    def click_order_now_btn(self):
        self.click(self.main_locators.ORDER_NOW_BTN)

    @allure.step('Получить значение счетчика у "Идентификатор заказа"')
    def get_order_id_counter_value(self):
        counter_text = self.get_text(self.main_locators.TOTAL_ORDERS)
        return int(counter_text) if counter_text.isdigit() else 0

    @allure.step('Получить реальный номер заказа (не 9999)')
    def get_real_order_number(self):
        """Получает номер только что созданного заказа с использованием WebDriverWait"""
        try:
            # Определяем условие для ожидания
            def is_real_order_number(driver):
                try:
                    text = self.get_text(self.main_locators.TOTAL_ORDERS)
                    number = int(text.strip())
                    # Ждем пока номер не станет отличным от 9999 и больше 1000
                    return number != 9999 and number > 1000
                except (ValueError, AttributeError):
                    return False
            
            # Используем WebDriverWait с явным ожиданием (до 10 секунд)
            WebDriverWait(self.driver, 10).until(is_real_order_number)
            
            # Получаем финальный номер заказа
            text = self.get_text(self.main_locators.TOTAL_ORDERS)
            order_number = int(text.strip())
            
            return order_number
            
        except TimeoutException:
            # Логируем для отладки
            print("Внимание: не удалось получить реальный номер заказа в течение 10 секунд")
            return 0
        except Exception as e:
            print(f"Ошибка при получении номера заказа: {str(e)}")
            return 0