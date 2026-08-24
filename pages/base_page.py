from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import allure

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click_element(self, locator):
        with allure.step(f"Клик по элементу {locator}"):
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()

    def get_text(self, locator):
        with allure.step(f"Получение текста элемента {locator}"):
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.text

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def is_element_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_element_invisible(self, locator):
        self.wait.until(EC.invisibility_of_element_located(locator))
