from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    NAME_INPUT = (By.CSS_SELECTOR, "[data-testid='register-name']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "[data-testid='register-email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "[data-testid='register-password']")
    SUBMIT_BTN = (By.CSS_SELECTOR, "[data-testid='register-submit']")
    SUCCESS_ALERT = (By.CSS_SELECTOR, "[data-testid='register-success']")

    def register(self, full_name: str, email: str, password: str):
        self.open("/register")
        self.type_text(self.NAME_INPUT, full_name)
        self.type_text(self.EMAIL_INPUT, email)
        self.type_text(self.PASSWORD_INPUT, password)
        self.click(self.SUBMIT_BTN)
