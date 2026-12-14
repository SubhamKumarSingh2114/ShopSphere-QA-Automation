import concurrent.futures
import uuid
import pytest
from utils.api_client import APIClient
from utils.config import CUSTOMER_EMAIL, CUSTOMER_PASSWORD, SECOND_CUSTOMER_EMAIL, SECOND_CUSTOMER_PASSWORD


@pytest.mark.api
@pytest.mark.inventory
def test_concurrent_orders_never_make_inventory_negative(admin_client):
    sku = f"CONC-{uuid.uuid4().hex[:6].upper()}"
    prod = admin_client.post(
        "/api/products",
        json={"name": "Limited Stock Item", "price": 50.0, "stock_quantity": 1, "sku": sku},
    ).json()
    pid = prod["id"]

    c1 = APIClient()
    c1.login(CUSTOMER_EMAIL, CUSTOMER_PASSWORD)
    c1.post("/api/cart/items", json={"product_id": pid, "quantity": 1})

    c2 = APIClient()
    c2.login(SECOND_CUSTOMER_EMAIL, SECOND_CUSTOMER_PASSWORD)
    c2.post("/api/cart/items", json={"product_id": pid, "quantity": 1})

    def place(client):
        return client.post("/api/orders", json={"shipping_address": "Concurrent Test Ave"}).status_code

    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
        results = list(ex.map(place, [c1, c2]))

    # Exactly one should succeed (201) and one should fail (400)
    assert sorted(results) == [201, 400]
    final_prod = admin_client.get(f"/api/products/{pid}").json()
    assert final_prod["stock_quantity"] == 0
