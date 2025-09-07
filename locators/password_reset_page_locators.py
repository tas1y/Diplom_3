from selenium.webdriver.common.by import By


class PasswordResetPageLocators:

    PASSWORD_FIELD = By.XPATH, "//label[text()='Пароль']/parent::div"
    SHOW_PASSWORD_BUTTON = By.XPATH, ".//div[contains(@class, 'input__icon')]"
