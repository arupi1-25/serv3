from fastapi import APIRouter, Depends
from mysite.database.models import Order
from mysite.database.schema import OrderOutSchema,OrderCreateSchema
from mysite.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List

order_router = APIRouter(prefix='/order',tags=['Order'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@order_router.post('/',response_model=OrderOutSchema)
async def create_order(order: OrderCreateSchema,db: Session = Depends(get_db)):
    order_db = Order(**order.dict())
    db.add(order_db)
    db.commit()
    db.refresh(order_db)
    return order_db


@order_router.get('/',response_model=List[OrderOutSchema])
async def list_order(db: Session = Depends(get_db)):
     return db.query(Order).all()