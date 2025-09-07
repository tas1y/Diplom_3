import allure
import urls
from locators.main_page_locators import MainPageLocators as MPL
from pages.base_page import BasePage
from random import choice


class MainPage(BasePage):

    @allure.step('Кликаем по кнопке "Личный кабинет"')
    def click_profile_link(self):
        self.find_element_with_wait(MPL.PROFILE_LINK)
        self.click_on_element(MPL.PROFILE_LINK)

    @allure.step('Ожидаем загрузки главной страницы')
    def wait_for_load_main_page(self):
        self.wait_for_url(urls.BASE_URL)
        self.find_element_with_wait(MPL.INGREDIENTS_LIST)

    @allure.step('Кликаем по кнопке "Лента заказов"')
    def click_feed_button(self):
        self.find_element_with_wait(MPL.FEED_BUTTON)
        self.click_on_element(MPL.FEED_BUTTON)

    @allure.step('Кликаем на ингредиент')
    def click_on_ingredient(self):
        self.find_element_with_wait(MPL.FIRST_INGREDIENT)
        self.click_on_element(MPL.FIRST_INGREDIENT)

    @allure.step('Находим модальное окно деталей ингредиента')
    def find_ingredient_modal(self):
        element = self.find_element_with_wait(MPL.INGREDIENT_MODAL_HEADER)
        return element

    @allure.step('Закрываем модальное окно деталей ингредиента')
    def close_ingredient_modal(self):
        self.find_element_with_wait(MPL.CLOSE_MODAL_BUTTON)
        self.click_on_element(MPL.CLOSE_MODAL_BUTTON)

    @allure.step('Проверяем видимость модального окна деталей ингредиента')
    def check_visibility_modal(self):
        return self.check_visibility_of_element(MPL.INGREDIENT_MODAL_HEADER)

    @allure.step('Выбираем ингредиент из списка')
    def choose_ingredient(self):
        ingredients = self.driver.find_elements(*MPL.INGREDIENTS_LIST)
        selected_ingredient = choice(ingredients)
        return selected_ingredient

    @allure.step('Добавляем выбранный ингредиент в заказ')
    def add_ingredient(self, ingredient):
        basket = self.find_element_with_wait(MPL.BASKET)
        self.drag_n_drop(ingredient, basket)

    @allure.step('Находим счетчик выбранного ингредиента')
    def get_actual_counter(self, ingredient):
        ingredient_count = ingredient.text[0]
        return int(ingredient_count)

    @staticmethod
    @allure.step('Определяем ожидаемый счетчик для ингредиента')
    def expected_count(ingredient):
        ingredient_type = ingredient.text
        if 'булка' in ingredient_type:
            counter = 2
        else:
            counter = 1
        return int(counter)

    @allure.step('Кликаем по кнопке "Оформить заказ"')
    def click_order_button(self):
        self.find_element_with_wait(MPL.ORDER_BUTTON)
        self.click_on_element(MPL.ORDER_BUTTON)

    @allure.step('Находим модальное окно заказа')
    def find_order_modal(self):
        element = self.find_element_with_wait(MPL.ORDER_MODAL_HEADER)
        return element

    @allure.step('Закрываем модальное окно заказа')
    def close_order_modal(self):
        self.find_element_with_wait(MPL.CLOSE_MODAL_BUTTON)
        self.click_on_element(MPL.CLOSE_MODAL_BUTTON)

    @allure.step('Ожидаем обновление номера заказа')
    def wait_create_order(self):
        order_number = "9999"
        while order_number == "9999":
            order_number = self.find_element_with_wait(MPL.ORDER_NUMBER).text
        return order_number

    @allure.step('Получаем номер заказа')
    def get_order_number(self):
        element = self.find_element_with_wait(MPL.ORDER_NUMBER)
        return element.text
