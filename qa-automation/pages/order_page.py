from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrderPage(BasePage):
    ORDERS_LIST = (By.CSS_SELECTOR, "[data-testid='orders-list']")

    def open_orders(self):
        self.open("/orders")
        return self.find(self.ORDERS_LIST)
