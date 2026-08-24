import allure
from pages.main_page import MainPage
from locators import MainPageLocators

@allure.epic("Навигация")
class TestNavigation:

    @allure.title("Переход по клику на «Конструктор»")
    def test_click_constructor(self, main_page):
        main_page.click_constructor()
        assert main_page.is_element_visible(MainPageLocators.INGREDIENT), "Ингредиенты не отображаются на странице конструктора"

    @allure.title("Переход по клику на «Лента заказов»")
    def test_click_order_feed(self, main_page):
        main_page.click_order_feed()
        assert "feed" in main_page.driver.current_url