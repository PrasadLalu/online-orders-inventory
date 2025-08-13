from enum import Enum
from typing import Optional
from pydantic import BaseModel, conint


class OrderStatus(str, Enum):
    PENDING = "pending"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELED = "canceled"


class OrderCreate(BaseModel):
    product_id: int
    quantity: conint(gt=0)
    status: OrderStatus


class OrderUpdate(BaseModel):
    quantity: Optional[conint(gt=0)] = None
    status: Optional[OrderStatus] = None


class OrderRead(BaseModel):
    id: int
    product_id: int
    quantity: int
    status: OrderStatus
