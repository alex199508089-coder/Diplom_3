import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage

BASE_URL = "https://stellarburgers.education-services.ru"

@pytest.fixture(scope="function")
def browser(request):
    browser_name = request.config.getoption("--browser", default="chrome")
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Неподдерживаемый браузер: {browser_name}")
    driver.get(BASE_URL)
    driver.maximize_window()
    yield driver
    driver.quit()

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="Браузер: chrome или firefox")

@pytest.fixture
def main_page(browser):
    return MainPage(browser)

@pytest.fixture
def order_feed_page(browser):
    return OrderFeedPage(browser)