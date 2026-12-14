from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProductPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "[data-testid='product-search']")
    PRODUCT_GRID = (By.CSS_SELECTOR, "[data-testid='product-grid']")
    MESSAGE_ALERT = (By.CSS_SELECTOR, "[data-testid='catalog-message']")
    NAV_CART = (By.CSS_SELECTOR, "[data-testid='nav-cart']")

    def search_product(self, query: str):
        self.type_text(self.SEARCH_INPUT, query)

    def add_first_available_to_cart(self):
        btn = self.click((By.CSS_SELECTOR, "button[data-testid^='add-to-cart-']:not([disabled])"))
        return btn

    def go_to_cart(self):
        self.click(self.NAV_CART)
