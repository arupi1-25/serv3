from fastapi import FastAPI
import uvicorn
from mysite.api import order
from mysite.admin.setup import setup_admin

order_app = FastAPI()
order_app.include_router(order.order_router)
setup_admin(order_app)


if __name__ == '__main__':
    uvicorn.run(order_app, host='127.0.0.1', port=8002)