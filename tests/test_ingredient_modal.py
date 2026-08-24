import allure
from pages.main_page import MainPage

@allure.epic("Модальное окно ингредиента")
class TestIngredientModal:

    @allure.title("Клик на ингредиент открывает модалку с деталями")
    def test_ingredient_modal_opens(self, main_page):
        main_page.click_first_ingredient()
        assert main_page.is_modal_open(), "Модальное окно не открылось"

    @allure.title("Модалка закрывается по клику на крестик")
    def test_modal_closes_by_cross(self, main_page):
        main_page.click_first_ingredient()
        assert main_page.is_modal_open(), "Модальное окно не открылось"
        main_page.close_modal()
        main_page.wait_modal_closed()
        assert not main_page.is_modal_open(), "Модальное окно не закрылось"
