from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AdminPage(BasePage):
    KPIS = (By.CSS_SELECTOR, "[data-testid='admin-kpis']")
    ACCESS_DENIED = (By.CSS_SELECTOR, "[data-testid='access-denied']")
    PROD_NAME = (By.CSS_SELECTOR, "[data-testid='admin-prod-name']")
    PROD_SKU = (By.CSS_SELECTOR, "[data-testid='admin-prod-sku']")
    PROD_PRICE = (By.CSS_SELECTOR, "[data-testid='admin-prod-price']")
    PROD_STOCK = (By.CSS_SELECTOR, "[data-testid='admin-prod-stock']")
    CREATE_BTN = (By.CSS_SELECTOR, "[data-testid='admin-create-prod-btn']")
    ADMIN_MSG = (By.CSS_SELECTOR, "[data-testid='admin-message']")

    def create_product(self, name: str, sku: str, price: str, stock: str):
        self.type_text(self.PROD_NAME, name)
        self.type_text(self.PROD_SKU, sku)
        self.type_text(self.PROD_PRICE, price)
        self.type_text(self.PROD_STOCK, stock)
        self.click(self.CREATE_BTN)
