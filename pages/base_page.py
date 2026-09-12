import allure
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver, timeout: int = 15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)


    @allure.step("Поиск элемента {locator}")
    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Поиск всех элементов {locator}")
    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Поиск дочернего элемента {locator}")
    def find_child(self, parent, locator):
        return parent.find_element(*locator)

    @allure.step("Поиск всех дочерних элементов {locator}")
    def find_children(self, parent, locator):
        return parent.find_elements(*locator)


    @allure.step("Клик по элементу {locator}")
    def click_element(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    @allure.step("Получение текста элемента {locator}")
    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text


    @allure.step("Проверка видимости элемента {locator}")
    def is_element_visible(self, locator) -> bool:
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @allure.step("Ожидание исчезновения элемента {locator}")
    def wait_element_invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Ожидание появления элемента {locator}")
    def wait_element_visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    @allure.step("Ожидание, пока значение не станет больше {old_value}")
    def wait_value_greater(self, value_getter, old_value: int, timeout: int = 10):
        WebDriverWait(self.driver, timeout).until(
            lambda d: value_getter() > old_value
        )
        return value_getter()


    @allure.step("Прокрутка до элемента")
    def scroll_to_element(self, element):
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", element
        )

    @allure.step("Выполнение JavaScript-скрипта")
    def execute_script(self, script: str, *args):
        return self.driver.execute_script(script, *args)


    @allure.step("Перетаскивание элемента в целевую область")
    def drag_and_drop(self, source, target):
        """Симуляция HTML5 drag-and-drop через JS — работает в Chrome и Firefox."""
        js = """
        function simulateDragAndDrop(sourceNode, targetNode) {
            const dataTransfer = new DataTransfer();
            function fire(type, node) {
                node.dispatchEvent(new DragEvent(type, {
                    bubbles: true,
                    cancelable: true,
                    dataTransfer: dataTransfer
                }));
            }
            fire('dragstart', sourceNode);
            fire('dragenter', targetNode);
            fire('dragover',  targetNode);
            fire('drop',      targetNode);
            fire('dragend',   sourceNode);
        }
        simulateDragAndDrop(arguments[0], arguments[1]);
        """
        self.driver.execute_script(js, source, target)