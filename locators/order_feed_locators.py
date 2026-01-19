from selenium.webdriver.common.by import By


class OrderFeedLocators:
    def __init__(self):
        self.TOTAL_ORDERS = (By.XPATH, f"//p[text()='Выполнено за все время:']/following-sibling::p")
        self.TODAY_ORDERS = (By.XPATH, f"//p[text()='Выполнено за сегодня:']/following-sibling::p")
        self.ORDERS_IN_PROGRESS = (By.XPATH, f"//ul[contains(@class, 'OrderFeed_orderListReady')]//li")
