from selenium.webdriver.common.by import By


class ProfilePageLocators:

    NAME_FIELD = By.XPATH, './/label[text()="Имя"]/parent::div/input'
    ORDER_HISTORY = By.LINK_TEXT, "История заказов"
    EXIT_BUTTON = By.XPATH, ".//button[text()='Выход']"
    ORDER_NUMBER = By.XPATH, ".//a/div/p[contains(@class,'text text_type_digits-default')]"
