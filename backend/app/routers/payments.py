import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.order import Order, OrderStatus, Payment, PaymentStatus
from app.models.user import User, UserRole
from app.schemas.order import PaymentCreate, PaymentOut

router = APIRouter(prefix="/api/payments", tags=["Payments (Simulated)"])


@router.post("", response_model=PaymentOut, status_code=status.HTTP_201_CREATED)
def process_simulated_payment(
    payload: PaymentCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    order = db.query(Order).filter(Order.id == payload.order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")

    if order.user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to pay for this order")

    if order.status == OrderStatus.CANCELLED:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot pay for a cancelled order")

    if order.is_paid == 1:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Order is already paid")

    tx_ref = f"TEST-TXN-{uuid.uuid4().hex[:12].upper()}"
    is_success = payload.simulate_outcome == "SUCCESS"

    payment = Payment(
        order_id=order.id,
        user_id=current_user.id,
        amount=order.total_amount,
        status=PaymentStatus.SUCCESS if is_success else PaymentStatus.FAILED,
        transaction_reference=tx_ref,
        payment_method=payload.payment_method,
        is_test_payment=1,
        failure_reason=None if is_success else (payload.failure_reason or "Simulated payment declined"),
    )
    db.add(payment)

    if is_success:
        order.is_paid = 1
        if order.status == OrderStatus.PENDING:
            order.status = OrderStatus.CONFIRMED

    db.commit()
    db.refresh(payment)
    return payment


@router.get("/{payment_id}", response_model=PaymentOut)
def get_payment(
    payment_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    payment = db.query(Payment).filter(Payment.id == payment_id).first()
    if not payment:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Payment not found")

    if payment.user_id != current_user.id and current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to view this payment")

    return payment
