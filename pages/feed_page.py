import allure
import urls
from locators.feed_page_locators import FeedPageLocators as FPL
from pages.base_page import BasePage


class FeedPage(BasePage):
    
    @allure.step('Ожидаем загрузки страницы "Лента заказов"')
    def wait_for_load_feed_page(self):
        self.wait_for_url(urls.FEED_PAGE)

    @allure.step('Кликаем на первый заказ в ленте заказов')
    def click_first_feed_order(self):
        self.find_element_with_wait(FPL.FIRST_ORDER)
        self.click_on_element(FPL.FIRST_ORDER)

    @allure.step('Находим модальное окно заказа')
    def find_order_modal(self):
        element = self.find_element_with_wait(FPL.ORDER_MODAL_HEADER)
        return element

    @allure.step('Получаем номер заказа пользователя')
    def get_order(self):
        element = self.find_element_with_wait(FPL.ORDERS)
        return element.text
    
    @allure.step('Получаем список заказов, находящихся в работе')
    def get_order_in_work(self):
        self.find_element_with_wait(FPL.EMPTY_ORDERS_IN_WORK)
        self.wait_disappear_element(FPL.EMPTY_ORDERS_IN_WORK)
        element = self.find_element_with_wait(FPL.ORDER_IN_WORK)
        return element.text.lstrip('#')

    @allure.step('Получаем количество заказов за все время')
    def get_count_of_orders_all_time(self):
        element = self.find_element_with_wait(FPL.ORDER_COUNTER_ALL_TIME)
        return int(element.text)

    @allure.step('Получаем количество заказов за сегодня')
    def get_count_of_orders_by_day(self):
        element = self.find_element_with_wait(FPL.ORDER_COUNTER_BY_DAY)
        return int(element.text)
