from datetime import datetime
from decimal import Decimal
from typing import List, Optional
from pydantic import BaseModel, Field

from app.models.order import OrderStatus, PaymentStatus


class OrderCreate(BaseModel):
    shipping_address: str = Field(..., min_length=5, max_length=500)


class OrderItemOut(BaseModel):
    id: int
    product_id: Optional[int]
    product_name: str
    quantity: int
    unit_price: Decimal

    model_config = {"from_attributes": True}


class PaymentOut(BaseModel):
    id: int
    order_id: int
    amount: Decimal
    status: PaymentStatus
    transaction_reference: str
    payment_method: str
    is_test_payment: bool
    failure_reason: Optional[str] = None
    created_at: datetime

    model_config = {"from_attributes": True}


class OrderOut(BaseModel):
    id: int
    order_number: str
    user_id: int
    status: OrderStatus
    total_amount: Decimal
    shipping_address: str
    is_paid: bool
    created_at: datetime
    updated_at: datetime
    items: List[OrderItemOut] = []
    payments: List[PaymentOut] = []

    model_config = {"from_attributes": True}


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class PaymentCreate(BaseModel):
    order_id: int
    simulate_outcome: str = Field("SUCCESS", pattern="^(SUCCESS|FAILED)$")
    payment_method: str = Field("TEST_CARD", max_length=50)
    failure_reason: Optional[str] = None
