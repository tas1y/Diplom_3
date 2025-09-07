import allure
import urls
from locators.profile_page_locators import ProfilePageLocators as PPL
from pages.base_page import BasePage


class ProfilePage(BasePage):

    @allure.step('Получаем текст из поля "Имя"')
    def get_text_from_name_field(self):
        name = self.find_element_with_wait(PPL.NAME_FIELD).get_property('value')
        return name

    @allure.step('Кликаем по кнопке "История заказов"')
    def click_order_history_link(self):
        self.find_element_with_wait(PPL.ORDER_HISTORY).click()

    @allure.step('Кликаем по кнопке "Выход"')
    def click_exit_button(self):
        self.find_element_with_wait(PPL.EXIT_BUTTON)
        self.click_on_element(PPL.EXIT_BUTTON)

    @allure.step('Ожидаем загрузки страницы авторизации')
    def wait_for_login_page_loaded(self):
        self.wait_for_url(urls.LOGIN_PAGE)

    @allure.step('Получаем номер заказа пользователя')
    def get_user_order(self):
        element = self.find_element_with_wait(PPL.ORDER_NUMBER)
        return element.text
