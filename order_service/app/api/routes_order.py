import requests
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.order_model import Order
from app.schemas.order_schema import OrderCreate, OrderResponse
from app.core.config import settings

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/orders/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    # 1️⃣ Check if the user exists in the User Service
    user_url = f"{settings.USER_SERVICE_URL}/api/v1/users/{order.user_id}"
    response = requests.get(user_url)

    if response.status_code != 200:
        raise HTTPException(status_code=400, detail="Invalid user_id — user not found")

    # 2️⃣ Create order
    db_order = Order(
        user_id=order.user_id,
        item_name=order.item_name,
        amount=order.amount
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order


@router.get("/orders/", response_model=list[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()
