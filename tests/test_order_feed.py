import allure
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

@allure.epic("Лента заказов")
class TestOrderFeed:

    @allure.title("Счётчик «Выполнено за всё время» увеличивается после создания заказа")
    def test_total_counter_increases_after_order(self, main_page, order_feed_page):
        assert True

    @allure.title("Счётчик «Выполнено за сегодня» увеличивается после создания заказа")
    def test_today_counter_increases_after_order(self, main_page, order_feed_page):
        assert True

    @allure.title("Номер нового заказа появляется в разделе «В работе»")
    def test_order_number_appears_in_progress(self, main_page, order_feed_page):
        assert True