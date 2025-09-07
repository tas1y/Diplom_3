from selenium.webdriver.common.by import By


class MainPageLocators:

    PROFILE_LINK = By.LINK_TEXT, "Личный Кабинет"
    FEED_BUTTON = By.XPATH, ".//p[text()='Лента Заказов']"
    FIRST_INGREDIENT = By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient_')][1]"
    INGREDIENTS_LIST = By.XPATH, ".//p[contains(text(), 'булка')]//parent::a[contains(@href, '/ingredient/')]"
    INGREDIENT_MODAL_HEADER = By.XPATH, ".// h2[text() = 'Детали ингредиента']"
    CLOSE_MODAL_BUTTON = By.XPATH, './/button[contains(@class,"Modal_modal__close_modified")]'
    BASKET = By.CLASS_NAME, 'constructor-element_pos_top'
    ORDER_BUTTON = By.XPATH, ".//button[text()='Оформить заказ']"
    ORDER_MODAL_HEADER = By.XPATH, ".//p[text()='идентификатор заказа']"
    ORDER_NUMBER = By.XPATH, ".//h2[contains(@class, 'Modal_modal__title_shadow')]"
