import uuid
import pytest
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


@pytest.mark.ui
def test_journey1_full_e2e_checkout_ui(driver):
    email = f"e2e_{uuid.uuid4().hex[:8]}@shopsphere.com"
    password = "Password@123"

    reg = RegisterPage(driver)
    reg.register("E2E Customer", email, password)
    reg.find(reg.SUCCESS_ALERT)

    LoginPage(driver).login(email, password)
    prod = ProductPage(driver)
    prod.find(prod.PRODUCT_GRID)
    prod.add_first_available_to_cart()
    prod.find(prod.MESSAGE_ALERT)
    prod.go_to_cart()

    cart = CartPage(driver)
    cart.proceed_to_checkout()

    checkout = CheckoutPage(driver)
    checkout.complete_checkout("999 E2E Automation Way, QA City", "SUCCESS")
    assert checkout.find(checkout.CONFIRMATION_CARD).is_displayed()
    assert checkout.find(checkout.PAYMENT_BADGE).text == "SUCCESS"
