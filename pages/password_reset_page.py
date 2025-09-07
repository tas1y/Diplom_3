import allure
import urls
from locators.password_reset_page_locators import PasswordResetPageLocators as PRPL
from pages.base_page import BasePage


class ResetPage(BasePage):

    @allure.step('Ожидаем загрузки страницы сброса пароля')
    def wait_for_reset_page_loaded(self):
        self.wait_for_url(urls.RESET_PAGE)

    @allure.step('Нажимаем на кнопку показа пароля')
    def click_on_show_password(self):
        self.find_element_with_wait(PRPL.SHOW_PASSWORD_BUTTON)
        self.click_on_element(PRPL.SHOW_PASSWORD_BUTTON)

    @allure.step('Получаем класс поля ввода пароля')
    def get_password_field_class(self):
        element = self.find_element_with_wait(PRPL.PASSWORD_FIELD)
        return element.get_attribute('class')
