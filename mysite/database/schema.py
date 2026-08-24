from pydantic import BaseModel
from datetime import datetime


class OrderInputSchema(BaseModel):
    store_name:str
    product_name:str
    price:int
    created_date:datetime
    total_price:int

class OrderOutSchema(BaseModel):
    id: int
    user_id:int
    store_id:int
    store_name:str
    product_id:int
    product_name:str
    price:int
    product_count:int
    total_price:int
    created_date:datetime

class OrderCreateSchema(BaseModel):
    store_id: int
    product_id: int
    product_count: int