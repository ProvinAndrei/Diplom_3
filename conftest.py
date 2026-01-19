import pytest
from selenium import webdriver
from pages.personal_account_page import PersonalAccountPage
from data.user_data import UserData
import allure


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="browser: chrome or firefox")


@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser")

    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise pytest.UsageError("--browser should be chrome or firefox")

    driver.maximize_window()
    yield driver
    driver.quit()


@pytest.fixture
def authorized_user(driver):
    login_page = PersonalAccountPage(driver)
    user_data = UserData()

    with allure.step('Выполняем авторизацию'):
        login_page.open_login_page()
        login_page.login(user_data.email, user_data.password)
        assert login_page.is_login_successful(), 'Авторизация не удалась'
    yield driver
