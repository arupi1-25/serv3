from mysite.database.models import (Order)

from sqladmin import ModelView

class OrderAdmin(ModelView, model=Order):
    column_list = [Order.store_name, Order.product_name,Order.price]