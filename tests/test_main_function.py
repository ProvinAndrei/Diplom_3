import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.personal_account_page import PersonalAccountPage


@allure.suite('Проверка основной функциональности')
class TestMainFunctionality:

    @allure.title('Переход по клику на «Конструктор»')
    def test_click_constructor_proceed(self, driver):
        main_page = MainPage(driver)
        pa_page = PersonalAccountPage(driver)
        pa_page.open_login_page()
        main_page.click_designer_btn()
        main_page.is_main_page_opened()

    @allure.title('Переход по клику на раздел «Лента заказов»')
    def test_click_order_feed_proceed(self, driver):
        main_page = MainPage(driver)
        order_feed_page = OrderFeedPage(driver)
        main_page.open_main_page()
        main_page.click_order_feed_btn()
        order_feed_page.is_order_feed_page_opened()

    @allure.title('Если кликнуть на ингредиент, появится всплывающее окно с деталями')
    def test_ingredient_click_opens_details_popup(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_first_bun_ingredient()
        main_page.assert_ingredients_modal_window_elements()

    @allure.title('Всплывающее окно закрывается кликом по крестику;')
    def test_modal_closes_on_x_click(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_first_bun_ingredient()
        main_page.assert_ingredients_modal_window_elements()
        main_page.click_close_btn_ingredient_modal_window()
        main_page.not_assert_ingredients_modal_window_element()

    @allure.title('При добавлении ингредиента в заказ счётчик этого ингредиента увеличивается.')
    def test_ingredient_counter_increases_when_added_to_order(self, driver):
        main_page = MainPage(driver)
        main_page.open_main_page()
        initial_counter = main_page.get_fluorescent_bun_counter_value()
        main_page.drag_fluorescent_bun_to_constructor()
        new_counter = main_page.get_fluorescent_bun_counter_value()
        assert new_counter == initial_counter + 2, f'Счетчик не увеличился. Было: {initial_counter}, стало: {new_counter}'