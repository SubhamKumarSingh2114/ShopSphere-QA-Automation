from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    PROCEED_CHECKOUT_BTN = (By.CSS_SELECTOR, "[data-testid='proceed-checkout']")
    EMPTY_CART = (By.CSS_SELECTOR, "[data-testid='empty-cart']")
    CART_TOTAL = (By.CSS_SELECTOR, "[data-testid='cart-total']")

    def increment_first_item(self):
        self.click((By.CSS_SELECTOR, "button[data-testid^='qty-inc-']"))

    def remove_first_item(self):
        self.click((By.CSS_SELECTOR, "button[data-testid^='remove-item-']"))

    def proceed_to_checkout(self):
        self.click(self.PROCEED_CHECKOUT_BTN)
