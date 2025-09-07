from selenium.webdriver.common.by import By


class FeedPageLocators:
    FIRST_ORDER = By.XPATH, '(.//a[contains(@class, "OrderHistory_link")])[1]'
    ORDER_MODAL_HEADER = By.XPATH, './/div[contains(@class, "Modal_orderBox")]'
    ORDERS = By.XPATH, './/div[contains(@class, "OrderFeed_contentBox")]/ul/li[1]/a/div/p[@class = "text text_type_digits-default"]'
    ORDER_IN_WORK = By.XPATH, './/ul[contains(@class,"OrderFeed_orderListReady")]/li'
    EMPTY_ORDERS_IN_WORK = By.XPATH, './/li[text()="Все текущие заказы готовы!"]'
    ORDER_COUNTER_ALL_TIME = By.XPATH, '//p[text()="Выполнено за все время:"]/following-sibling::p'
    ORDER_COUNTER_BY_DAY = By.XPATH, '//p[text()="Выполнено за сегодня:"]/following-sibling::p'
