import allure

from pages.main_page import MainPage


@allure.epic("Конструктор бургера")
class TestConstructor:

    @allure.title("Счётчик ингредиента увеличивается при добавлении в заказ")
    def test_ingredient_counter_increases(self, main_page: MainPage):
        initial_counter = main_page.get_ingredient_counter(0)

        main_page.add_ingredient_to_order(0)
        main_page.wait_ingredient_counter_increase(0, old_value=initial_counter)

        new_counter = main_page.get_ingredient_counter(0)
        assert new_counter > initial_counter, (
            f"Счётчик не увеличился: было {initial_counter}, стало {new_counter}"
        )
