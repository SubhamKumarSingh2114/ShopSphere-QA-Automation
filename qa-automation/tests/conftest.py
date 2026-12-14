import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.api_client import APIClient
from utils.config import (
    ADMIN_EMAIL,
    ADMIN_PASSWORD,
    CUSTOMER_EMAIL,
    CUSTOMER_PASSWORD,
    SECOND_CUSTOMER_EMAIL,
    SECOND_CUSTOMER_PASSWORD,
)


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def customer_client():
    client = APIClient()
    resp = client.login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    assert resp.status_code == 200, f"Customer login failed: {resp.text}"
    return client


@pytest.fixture
def second_customer_client():
    client = APIClient()
    resp = client.login(SECOND_CUSTOMER_EMAIL, SECOND_CUSTOMER_PASSWORD)
    assert resp.status_code == 200, f"Second customer login failed: {resp.text}"
    return client


@pytest.fixture
def admin_client():
    client = APIClient()
    resp = client.login(ADMIN_EMAIL, ADMIN_PASSWORD)
    assert resp.status_code == 200, f"Admin login failed: {resp.text}"
    return client


@pytest.fixture
def driver(request):
    options = Options()
    if os.getenv("HEADLESS", "true").lower() == "true":
        options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1440,900")

    web_driver = webdriver.Chrome(options=options)
    web_driver.implicitly_wait(0)
    yield web_driver

    # Capture screenshot on failure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        os.makedirs("../reports/screenshots", exist_ok=True)
        web_driver.save_screenshot(f"../reports/screenshots/{request.node.name}.png")
    web_driver.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)
