import uuid
import pytest
from pages.login_page import LoginPage
from pages.admin_page import AdminPage
from pages.product_page import ProductPage
from utils.config import ADMIN_EMAIL, ADMIN_PASSWORD, CUSTOMER_EMAIL, CUSTOMER_PASSWORD


@pytest.mark.ui
def test_journey3_admin_create_product_ui(driver):
    LoginPage(driver).login(ADMIN_EMAIL, ADMIN_PASSWORD)
    admin = AdminPage(driver)
    admin.find(admin.KPIS)
    sku = f"UI-SKU-{uuid.uuid4().hex[:6].upper()}"
    admin.create_product("Selenium QA Gadget", sku, "79.99", "15")
    assert "created" in admin.find(admin.ADMIN_MSG).text.lower()


@pytest.mark.ui
def test_journey4_customer_denied_admin_page_ui(driver):
    LoginPage(driver).login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    ProductPage(driver).find(ProductPage.PRODUCT_GRID)
    admin = AdminPage(driver)
    admin.open("/admin")
    assert admin.find(admin.ACCESS_DENIED).is_displayed()
