from decimal import Decimal
from typing import List
from pydantic import BaseModel

from app.schemas.product import ProductOut


class AdminDashboardOut(BaseModel):
    total_customers: int
    total_products: int
    total_orders: int
    total_revenue: Decimal
    pending_orders: int
    failed_payments: int
    low_stock_products: List[ProductOut]
