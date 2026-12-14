import pytest
from pages.login_page import LoginPage
from pages.product_page import ProductPage
from pages.order_page import OrderPage
from utils.config import CUSTOMER_EMAIL, CUSTOMER_PASSWORD


@pytest.mark.ui
def test_order_history_visible_ui(driver):
    LoginPage(driver).login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    ProductPage(driver).find(ProductPage.PRODUCT_GRID)
    orders_list = OrderPage(driver).open_orders()
    assert orders_list.is_displayed()
