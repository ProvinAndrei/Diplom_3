from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import allure
from selenium.webdriver import ActionChains


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    @allure.step('Открыть страницу: {url}')
    def open(self, url):
        self.driver.get(url)

    @allure.step('Найти элемент по локатору: {locator}')
    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step('Ждать исчезновения элемента {locator}')
    def wait_until_element_disappears(self, locator, timeout=3):
        return self.wait.until(EC.invisibility_of_element_located(locator))

    @allure.step('Найти кликабельный элемент по локатору: {locator}')
    def find_clickable(self, locator):
        return self.wait.until(EC.element_to_be_clickable(locator))

    @allure.step('Кликнуть по элементу: {locator}')
    def click(self, locator):
        element = self.find_clickable(locator)
        element.click()

    @allure.step('Ввести текст "{text}" в элемент: {locator}')
    def send_keys(self, locator, text):
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    @allure.step('Проскроллить к элементу: {locator}')
    def scroll_to_element(self, locator):
        element = self.find(locator)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step('Найти все элементы по локатору: {locator}')
    def find_all_elements(self, locator):
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    @allure.step('Проверить отображение всех элементов из списка')
    def are_elements_displayed(self, locators_list):
        for locator in locators_list:
            if not self.find(locator).is_displayed():
                return False
        return True

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Получить текст элемента: {locator}')
    def get_text(self, locator):
        return self.find(locator).text

    @allure.step('Перетащить элемент {source_locator} на {target_locator}')
    def drag_and_drop(self, source_locator, target_locator):
        """Перетаскивает элемент из source в target"""
        source = self.find(source_locator)
        target = self.find(target_locator)

        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target).perform()

    @allure.step('Проверить, что элемент отображается')
    def is_element_displayed(self, locator):
        element = self.find(locator)
        return element.is_displayed()
