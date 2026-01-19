from selenium.webdriver.common.by import By


class MainLocators:
    def __init__(self):
        self.HEADER_MAIN_PAGE = (By.XPATH, "//h1[text()='Соберите бургер']")

        # Ингредиенты по тексту
        self.INGREDIENT_FLUORESCENT_BUN = (By.XPATH, "//p[text()='Флюоресцентная булка R2-D3']")
        self.INGREDIENT_KRATOR_BUN = (By.XPATH, "//p[text()='Краторная булка N-200i']")

        # Модальное окно "Детали ингредиента"
        self.MODAL_TITLE = (By.XPATH, "//h2[text()='Детали ингредиента']")
        self.MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified')]")
        self.MODAL_CALORIES = (By.XPATH, "//p[text()='Калории,ккал']")
        self.MODAL_PROTEINS = (By.XPATH, "//p[text()='Белки, г']")
        self.MODAL_FAT = (By.XPATH, "//p[text()='Жиры, г']")
        self.MODAL_CARBS = (By.XPATH, "//p[text()='Углеводы, г']")

        # Счетчик у первого ингридиента
        self.FLUORESCENT_BUN_COUNTER = (By.XPATH, f"//p[text()='Флюоресцентная булка R2-D3']/..//p[contains(@class, 'counter_counter__num')]")
        self.CONSTRUCTOR_AREA = (By.XPATH, f"//section[contains(@class, 'BurgerConstructor_basket__')]//ul")

        self.ORDER_NOW_BTN = (By.XPATH, "//button[text()='Оформить заказ']")

        self.TOTAL_ORDERS = (By.XPATH, f"//h2[contains(@class, 'Modal_modal__title') and contains(@class, 'text_type_digits-large')]")