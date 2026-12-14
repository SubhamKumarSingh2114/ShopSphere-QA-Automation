from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-testid='login-email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-testid='login-password']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "[data-testid='login-submit']")
    ERROR_ALERT = (By.CSS_SELECTOR, "[data-testid='login-error']")

    def login(self, email: str, password: str):
        self.open("/login")
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BTN)
