from pages.base_page import BasePage
from locators import MainPageLocators
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
import allure
import time

class MainPage(BasePage):

    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    def click_first_ingredient(self):
        ingredients = self.driver.find_elements(*MainPageLocators.INGREDIENT)
        if ingredients:
            ingredients[0].click()
        else:
            raise Exception("Ингредиенты не найдены")

    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    def is_modal_open(self):
        return self.is_element_visible(MainPageLocators.MODAL_OVERLAY)

    def wait_modal_closed(self):
        self.wait_element_invisible(MainPageLocators.MODAL_OVERLAY)

    def get_ingredient_counter(self, ingredient_index=0):
        ingredients = self.driver.find_elements(*MainPageLocators.INGREDIENT)
        if len(ingredients) > ingredient_index:
            counter = ingredients[ingredient_index].find_element(*MainPageLocators.INGREDIENT_COUNTER)
            return counter.text
        return "0"

    def add_ingredient_to_order(self, ingredient_index=0):
        ingredients = self.driver.find_elements(*MainPageLocators.INGREDIENT)
        if not ingredients:
            raise Exception("Ингредиенты не найдены")
        ingredient = ingredients[ingredient_index]

        self.driver.execute_script("arguments[0].scrollIntoView(true);", ingredient)
        time.sleep(0.2)

        constructor = self.driver.find_element(*MainPageLocators.CONSTRUCTOR_AREA)

        js_script = """
        function simulateDragDrop(sourceNode, targetNode) {
            var dataTransfer = new DataTransfer();
            var dragStartEvent = new DragEvent('dragstart', {
                dataTransfer: dataTransfer,
                bubbles: true,
                cancelable: true
            });
            sourceNode.dispatchEvent(dragStartEvent);

            var dropEvent = new DragEvent('drop', {
                dataTransfer: dataTransfer,
                bubbles: true,
                cancelable: true
            });
            targetNode.dispatchEvent(dropEvent);

            var dragEndEvent = new DragEvent('dragend', {
                dataTransfer: dataTransfer,
                bubbles: true,
                cancelable: true
            });
            sourceNode.dispatchEvent(dragEndEvent);
        }
        simulateDragDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(js_script, ingredient, constructor)
        time.sleep(0.5)

    def place_order(self):
        self.click_element(MainPageLocators.PLACE_ORDER_BUTTON)

    def get_order_number_from_modal(self):
        return self.get_text(MainPageLocators.ORDER_NUMBER_IN_MODAL)
