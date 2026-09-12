import allure

from pages.base_page import BasePage
from locators import MainPageLocators


class MainPage(BasePage):

    @allure.step("Клик по кнопке «Конструктор»")
    def click_constructor(self):
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step("Клик по кнопке «Лента заказов»")
    def click_order_feed(self):
        self.click_element(MainPageLocators.ORDER_FEED_BUTTON)

    @allure.step("Клик по первому ингредиенту")
    def click_first_ingredient(self):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT)
        if not ingredients:
            raise RuntimeError("Ингредиенты не найдены на странице")
        ingredients[0].click()

    @allure.step("Закрытие всплывающего окна ингредиента")
    def close_modal(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step("Проверка, что всплывающее окно открыто")
    def is_modal_open(self) -> bool:
        return self.is_element_visible(MainPageLocators.MODAL_OVERLAY)

    @allure.step("Ожидание закрытия всплывающего окна")
    def wait_modal_closed(self):
        self.wait_element_invisible(MainPageLocators.MODAL_OVERLAY)

    @allure.step("Получение значения счётчика ингредиента #{ingredient_index}")
    def get_ingredient_counter(self, ingredient_index: int = 0) -> int:
        ingredients = self.find_elements(MainPageLocators.INGREDIENT)
        if len(ingredients) <= ingredient_index:
            return 0
        counters = self.find_children(
            ingredients[ingredient_index], MainPageLocators.INGREDIENT_COUNTER
        )
        if not counters:
            return 0
        text = counters[0].text.strip()
        return int(text) if text.isdigit() else 0

    @allure.step("Добавление ингредиента #{ingredient_index} в конструктор")
    def add_ingredient_to_order(self, ingredient_index: int = 0):
        ingredients = self.find_elements(MainPageLocators.INGREDIENT)
        if not ingredients:
            raise RuntimeError("Ингредиенты не найдены на странице")
        ingredient = ingredients[ingredient_index]
        constructor = self.find_element(MainPageLocators.CONSTRUCTOR_AREA)
        self.scroll_to_element(ingredient)
        self.drag_and_drop(ingredient, constructor)

    @allure.step(
        "Ожидание увеличения счётчика ингредиента #{ingredient_index} "
        "(было {old_value})"
    )
    def wait_ingredient_counter_increase(
        self, ingredient_index: int, old_value: int, timeout: int = 10
    ) -> int:
        return self.wait_value_greater(
            value_getter=lambda: self.get_ingredient_counter(ingredient_index),
            old_value=old_value,
            timeout=timeout,
        )