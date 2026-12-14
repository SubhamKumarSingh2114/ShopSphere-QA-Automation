from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    ADDRESS_INPUT = (By.CSS_SELECTOR, "[data-testid='shipping-address']")
    OUTCOME_SELECT = (By.CSS_SELECTOR, "[data-testid='payment-outcome']")
    PLACE_ORDER_BTN = (By.CSS_SELECTOR, "[data-testid='place-order-btn']")
    CONFIRMATION_CARD = (By.CSS_SELECTOR, "[data-testid='order-confirmation']")
    PAYMENT_BADGE = (By.CSS_SELECTOR, "[data-testid='payment-status-badge']")

    def complete_checkout(self, address: str, outcome: str = "SUCCESS"):
        self.type_text(self.ADDRESS_INPUT, address)
        Select(self.find(self.OUTCOME_SELECT)).select_by_value(outcome)
        self.click(self.PLACE_ORDER_BTN)
