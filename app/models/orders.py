from sqlalchemy import Table, Column, Integer, DateTime, Enum, func

from app.core.database import metadata
from app.schemas.order import OrderStatus


orders = Table(
    "orders",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("product_id", Integer, nullable=False),
    Column("quantity", Integer, nullable=False),
    Column("status", Enum(OrderStatus, name="order_status"), nullable=True, default=OrderStatus.PENDING),
    Column("created_at", DateTime(timezone=True), server_default=func.now()),
    Column("updated_at", DateTime(timezone=True), onupdate=func.now())
)
