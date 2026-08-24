from .db import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import Integer, String,DateTime
from typing import Optional
from datetime import datetime


class Order(Base):
    __tablename__ = 'order'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    store_id: Mapped[int] = mapped_column(Integer)
    store_name: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    product_id: Mapped[int] = mapped_column(Integer)
    product_name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    price: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    product_count: Mapped[int] = mapped_column(Integer)
    total_price: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    created_date: Mapped[datetime] = mapped_column(DateTime,default=datetime.utcnow)