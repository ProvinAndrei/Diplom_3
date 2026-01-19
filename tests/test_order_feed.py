import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.personal_account_page import PersonalAccountPage


@allure.suite('Раздел «Лента заказов»')
class TestMainFunctionality:

    @allure.title('При создании нового заказа счётчик «Выполнено за всё время» увеличивается')
    def test_total_orders_counter_increases_on_new_order(self, authorized_user):
        main_page = MainPage(authorized_user)
        pa_page = PersonalAccountPage(authorized_user)
        order_page = OrderFeedPage(authorized_user)
        main_page.click_order_feed_btn()
        initial_counter = order_page.get_completed_total_order_counter_value()
        main_page.open_main_page()
        main_page.drag_fluorescent_bun_to_constructor()
        main_page.click_order_now_btn()
        order_page.open_order_feed_page()
        new_counter = order_page.get_completed_total_order_counter_value()
        assert new_counter == initial_counter + 1, f'Счетчик не увеличился. Было: {initial_counter}, стало: {new_counter}'

    @allure.title('При создании нового заказа счётчик «Выполнено за сегодня» увеличивается;')
    def test_total_today_orders_counter_increases_on_new_order(self, authorized_user):
        main_page = MainPage(authorized_user)
        pa_page = PersonalAccountPage(authorized_user)
        order_page = OrderFeedPage(authorized_user)
        main_page.click_order_feed_btn()
        initial_counter = order_page.get_completed_today_order_counter_value()
        main_page.open_main_page()
        main_page.drag_fluorescent_bun_to_constructor()
        main_page.click_order_now_btn()
        order_page.open_order_feed_page()
        new_counter = order_page.get_completed_today_order_counter_value()
        assert new_counter == initial_counter + 1, f'Счетчик не увеличился. Было: {initial_counter}, стало: {new_counter}'

    @allure.title('После оформления заказа его номер появляется в разделе «В работе»')
    def test_order_in_progress(self, authorized_user):
        main_page = MainPage(authorized_user)
        pa_page = PersonalAccountPage(authorized_user)
        order_page = OrderFeedPage(authorized_user)
        main_page.click_order_feed_btn()
        order_number = order_page.get_completed_total_order_counter_value()
        main_page.open_main_page()
        main_page.drag_fluorescent_bun_to_constructor()
        main_page.click_order_now_btn()
        order_page.open_order_feed_page()
        orders_in_progress = order_page.get_orders_in_progress_numbers()
        assert order_number + 1 in orders_in_progress, f'Заказ {order_number + 1} не найден в {orders_in_progress}'
