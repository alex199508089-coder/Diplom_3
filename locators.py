from selenium.webdriver.common.by import By


class MainPageLocators:
    CONSTRUCTOR_BUTTON = (By.XPATH, "//*[@id='root']/div/header/nav/ul/li[1]/a")
    ORDER_FEED_BUTTON = (By.XPATH, "//a[contains(@href, '/feed')]")

    INGREDIENT = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient_')]")
    INGREDIENT_COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter')]")

    CONSTRUCTOR_AREA = (By.XPATH, "/html/body/div/div/main/section[2]")

    MODAL_OVERLAY = (By.XPATH, "//div[contains(@class, 'Modal_modal_')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_')]")

    PLACE_ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")
    ORDER_NUMBER_IN_MODAL = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_')]")

    LOGIN_BUTTON = (By.XPATH, "//a[text()='Войти']")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")


class OrderFeedPageLocators:
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за всё время']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня']/following-sibling::p")
    ORDER_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady_')]//li")


class OrderFeedPageLocators:
    TOTAL_COUNTER = (By.XPATH, "//p[text()='Выполнено за всё время']/following-sibling::p")
    TODAY_COUNTER = (By.XPATH, "//p[text()='Выполнено за сегодня']/following-sibling::p")
    ORDER_IN_PROGRESS = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady_')]//li")