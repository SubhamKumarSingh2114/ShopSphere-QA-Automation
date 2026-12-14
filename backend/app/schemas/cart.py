from decimal import Decimal
from typing import List
from pydantic import BaseModel, Field


class CartItemAdd(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0, le=100)


class CartItemUpdate(BaseModel):
    quantity: int = Field(..., gt=0, le=100)


class CartItemOut(BaseModel):
    id: int
    product_id: int
    product_name: str
    unit_price: Decimal
    quantity: int
    subtotal: Decimal
    available_stock: int
    image_url: str | None = None


class CartOut(BaseModel):
    id: int
    items: List[CartItemOut]
    subtotal: Decimal
    total: Decimal
    item_count: int
