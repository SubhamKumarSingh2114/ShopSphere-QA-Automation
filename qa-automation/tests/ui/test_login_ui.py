import pytest
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from utils.config import CUSTOMER_EMAIL, CUSTOMER_PASSWORD


@pytest.mark.ui
def test_valid_login_ui(driver):
    login_page = LoginPage(driver)
    login_page.login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    product_page = ProductPage(driver)
    assert product_page.find(product_page.PRODUCT_GRID).is_displayed()


@pytest.mark.ui
def test_invalid_login_shows_error_ui(driver):
    login_page = LoginPage(driver)
    login_page.login(CUSTOMER_EMAIL, "WrongPass!123")
    err = login_page.find(login_page.ERROR_ALERT)
    assert "Invalid" in err.text
