import allure
from pages.main_page import MainPage

@allure.epic("Конструктор бургера")
class TestConstructor:

    @allure.title("Счётчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases(self, main_page):
        initial_counter = main_page.get_ingredient_counter(0)
        main_page.add_ingredient_to_order(0)
        new_counter = main_page.get_ingredient_counter(0)
        assert int(new_counter) > int(initial_counter) if initial_counter else int(new_counter) > 0
