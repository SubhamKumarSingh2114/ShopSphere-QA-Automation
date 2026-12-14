from decimal import Decimal
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import func
from sqlalchemy.orm import Session, joinedload

from app.core.database import get_db
from app.core.security import require_admin
from app.models.order import Order, OrderStatus, Payment, PaymentStatus
from app.models.product import Product
from app.models.user import User, UserRole
from app.schemas.admin import AdminDashboardOut
from app.schemas.auth import UserOut
from app.schemas.order import OrderOut, OrderStatusUpdate

router = APIRouter(prefix="/api/admin", tags=["Admin"])


@router.get("/dashboard", response_model=AdminDashboardOut)
def get_dashboard(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    total_customers = db.query(User).filter(User.role == UserRole.CUSTOMER).count()
    total_products = db.query(Product).filter(Product.is_active.is_(True)).count()
    total_orders = db.query(Order).count()
    pending_orders = db.query(Order).filter(Order.status == OrderStatus.PENDING).count()
    failed_payments = db.query(Payment).filter(Payment.status == PaymentStatus.FAILED).count()

    revenue_val = (
        db.query(func.coalesce(func.sum(Payment.amount), 0))
        .filter(Payment.status == PaymentStatus.SUCCESS)
        .scalar()
    )
    low_stock_products = (
        db.query(Product)
        .options(joinedload(Product.category))
        .filter(Product.is_active.is_(True), Product.stock_quantity <= 5)
        .order_by(Product.stock_quantity.asc())
        .all()
    )

    return AdminDashboardOut(
        total_customers=total_customers,
        total_products=total_products,
        total_orders=total_orders,
        total_revenue=Decimal(str(revenue_val)),
        pending_orders=pending_orders,
        failed_payments=failed_payments,
        low_stock_products=low_stock_products,
    )


@router.get("/orders", response_model=List[OrderOut])
def list_all_orders(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    return (
        db.query(Order)
        .options(joinedload(Order.items), joinedload(Order.payments))
        .order_by(Order.id.desc())
        .all()
    )


@router.put("/orders/{order_id}/status", response_model=OrderOut)
def update_order_status(
    order_id: int,
    payload: OrderStatusUpdate,
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    order = (
        db.query(Order)
        .options(joinedload(Order.items), joinedload(Order.payments))
        .filter(Order.id == order_id)
        .first()
    )
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")

    order.status = payload.status
    db.commit()
    db.refresh(order)
    return order


@router.get("/customers", response_model=List[UserOut])
def list_customers(
    db: Session = Depends(get_db),
    _: User = Depends(require_admin),
):
    return db.query(User).filter(User.role == UserRole.CUSTOMER).order_by(User.id.desc()).all()
