import allure

from pages.base_page import BasePage
from locators import OrderFeedPageLocators


class OrderFeedPage(BasePage):

    @allure.step("Получение значения счётчика «Выполнено за всё время»")
    def get_total_orders_count(self) -> int:
        return int(self.get_text(OrderFeedPageLocators.TOTAL_COUNTER))

    @allure.step("Получение значения счётчика «Выполнено за сегодня»")
    def get_today_orders_count(self) -> int:
        return int(self.get_text(OrderFeedPageLocators.TODAY_COUNTER))

    @allure.step("Получение списка номеров заказов в работе")
    def get_orders_in_progress(self) -> list[str]:
        elements = self.find_elements(OrderFeedPageLocators.ORDER_IN_PROGRESS)
        return [el.text for el in elements]
