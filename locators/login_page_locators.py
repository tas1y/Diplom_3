from selenium.webdriver.common.by import By


class LoginPageLocators:

    EMAIL_FIELD = By.XPATH, ".//*[text()='Email']/following-sibling::input"
    PASSWORD_FIELD = By.XPATH, ".//input[@type = 'password']"
    LOGIN_BUTTON = By.XPATH, ".//button[text()='Войти']"
    RESTORE_PASS_LINK = By.LINK_TEXT, "Восстановить пароль"
    CONSTRUCTOR_BUTTON = By.LINK_TEXT, "Конструктор"
