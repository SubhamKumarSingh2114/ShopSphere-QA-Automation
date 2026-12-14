import pytest
from pages.product_page import ProductPage


@pytest.mark.ui
def test_browse_and_search_products_ui(driver):
    page = ProductPage(driver)
    page.open("/")
    assert page.find(page.PRODUCT_GRID).is_displayed()
    page.search_product("Laptop")
    assert "Laptop" in page.find(page.PRODUCT_GRID).text
