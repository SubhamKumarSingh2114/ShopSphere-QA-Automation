import pytest
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from utils.config import CUSTOMER_EMAIL, CUSTOMER_PASSWORD


@pytest.mark.ui
def test_journey2_cart_add_update_remove_ui(driver):
    LoginPage(driver).login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    prod_page = ProductPage(driver)
    prod_page.find(prod_page.PRODUCT_GRID)
    prod_page.add_first_available_to_cart()
    prod_page.find(prod_page.MESSAGE_ALERT)
    prod_page.go_to_cart()

    cart_page = CartPage(driver)
    cart_page.increment_first_item()
    cart_page.remove_first_item()
    assert cart_page.find(cart_page.EMPTY_CART).is_displayed()
