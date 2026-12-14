from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.config import UI_BASE_URL


class BasePage:
    def __init__(self, driver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path: str = "/"):
        self.driver.get(f"{UI_BASE_URL}{path}")

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        elem = self.wait.until(EC.element_to_be_clickable(locator))
        elem.click()
        return elem

    def type_text(self, locator, text: str):
        elem = self.find(locator)
        elem.clear()
        elem.send_keys(text)
        return elem
