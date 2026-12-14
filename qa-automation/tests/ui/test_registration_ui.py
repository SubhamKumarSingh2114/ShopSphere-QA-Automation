import uuid
import pytest
from pages.register_page import RegisterPage


@pytest.mark.ui
def test_customer_registration_ui(driver):
    email = f"ui_reg_{uuid.uuid4().hex[:8]}@shopsphere.com"
    page = RegisterPage(driver)
    page.register("UI Test User", email, "Password@123")
    alert = page.find(page.SUCCESS_ALERT)
    assert "Account created" in alert.text
