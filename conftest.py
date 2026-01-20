import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from pages.personal_account_page import PersonalAccountPage
from data.user_data import UserData
import allure


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", 
                     help="browser: chrome or firefox")
    parser.addoption("--headless", action="store_true", default=False,
                     help="run in headless mode")


@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser")
    headless = request.config.getoption("--headless")

    if browser_name == "chrome":
        options = ChromeOptions()
        if headless:
            options.add_argument("--headless")
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(options=options)
    elif browser_name == "firefox":
        options = FirefoxOptions()
        if headless:
            options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)
    else:
        raise pytest.UsageError("--browser should be chrome or firefox")

    driver.maximize_window()

    # Заменяем yield на return и используем addfinalizer для очистки
    def finalizer():
        driver.quit()

    request.addfinalizer(finalizer)

    return driver


@pytest.fixture
def authorized_user(driver):
    login_page = PersonalAccountPage(driver)
    user_data = UserData()

    with allure.step('Выполняем авторизацию'):
        login_page.open_login_page()
        login_page.login(user_data.email, user_data.password)
        assert login_page.is_login_successful(), 'Авторизация не удалась'

    # Заменяем yield на return
    return driver


# Дополнительные фикстуры для удобства (опционально)
@pytest.fixture
def main_page(driver):
    from pages.main_page import MainPage
    page = MainPage(driver)
    page.open_main_page()
    return page


@pytest.fixture
def order_feed_page(driver):
    from pages.order_feed_page import OrderFeedPage
    page = OrderFeedPage(driver)
    page.open_order_feed_page()
    return page
