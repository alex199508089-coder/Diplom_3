from pages.base_page import BasePage
from locators import OrderFeedPageLocators
import allure

class OrderFeedPage(BasePage):

    def get_total_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TOTAL_COUNTER))

    def get_today_orders_count(self):
        return int(self.get_text(OrderFeedPageLocators.TODAY_COUNTER))

    def get_orders_in_progress(self):
        elements = self.driver.find_elements(*OrderFeedPageLocators.ORDER_IN_PROGRESS)
        return [el.text for el in elements]
