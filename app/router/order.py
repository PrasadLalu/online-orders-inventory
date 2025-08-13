from fastapi import APIRouter, HTTPException, status
from app.core.database import database
from app.models.orders import orders
from app.schemas.order import OrderCreate, OrderUpdate
import app.services.order as order_services


router = APIRouter()

# List all orders
@router.get("/orders")
async def list_orders():
    return await order_services.find_orders()

# Create new order
@router.post("/orders", status_code=status.HTTP_201_CREATED)
async def create_order(payload: OrderCreate):
    return await order_services.create_order(payload)

# Find an order by order id
@router.get("/orders/{order_id}")
async def find_order_by_id(order_id: int):    
    return await order_services.find_order_by_id(order_id)

# Update order detail by order id
@router.put("/orders/{order_id}")
async def update_order(order_id: int, payload: OrderUpdate):  
    return await order_services.update_order(order_id, payload)

# Delete an order by order id
@router.delete("/orders/{order_id}")
async def delete_order(order_id: int):
    return await order_services.delete_order(order_id)
