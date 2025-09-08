import allure
import pytest
import requests
import urls
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from pages.login_page import LoginPage
from pages.main_page import MainPage


fake = Faker()


@allure.title('Запуск драйвера')
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    browser_name = request.param
    if browser_name == "chrome":
        browser = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    elif browser_name == "firefox":
        browser = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()))
    else:
        raise ValueError("Невозможно создать драйвер для этого браузера")
    browser.maximize_window()
    yield browser
    browser.quit()


@allure.title('Генерация данных пользователя')
@pytest.fixture
def user_data():
    return {
        "email": f"test_{fake.email()}",
        "password": fake.password(length=12),
        "name": fake.first_name()
    }


@allure.title('Регистрация пользователя')
@pytest.fixture
def registered_user(user_data):
    response = requests.post(urls.REGISTER_URL, json=user_data)
    token = response.json()['accessToken']
    yield {**user_data, 'token': token}
    headers = {"Authorization": token}
    requests.delete(urls.USER_URL, headers=headers)


@allure.title('Авторизация пользователя')
@pytest.fixture
def authorize_user(driver, registered_user):
    login_page = LoginPage(driver)
    main_page = MainPage(driver)
    driver.get(urls.LOGIN_PAGE)
    login_page.fill_user_data_form(registered_user['email'], registered_user['password'])
    main_page.wait_for_load_main_page()