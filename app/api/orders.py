from fastapi import APIRouter, HTTPException, status
from app.core.database import database
from app.models.orders import orders
from app.schemas.order import OrderCreate, OrderUpdate

router = APIRouter()

async def find_order(id: int):
    query = orders.select().where(orders.c.id == id)
    return await database.fetch_one(query)
    

# List all orders
@router.get("/orders")
async def list_orders():
    data = await database.fetch_all(orders.select())
    return {"orders": data}


# Create new order
@router.post("/orders", status_code=status.HTTP_201_CREATED)
async def create_order(payload: OrderCreate):
    # Validate product
    product_id = payload.product_id
    params = {"id": product_id}
   
    # query = orders.select().where(orders.c.id == product_id)
    # product =  await database.fetch_one(query)
    # if not product:
    #     raise HTTPException(status_code=404, detail=f'Product not found with: {product_id}')
    
    # Create new order
    query = orders.insert().values(
        product_id = product_id,
        status = payload.status,
        quantity = payload.quantity
    )
    id = await database.execute(query)

    # Find newly created order
    query = orders.select().where(orders.c.id == id)
    data = await database.fetch_one(query)
    return {"message": "New order created.", "order": data}


# Find an order by order id
@router.get("/orders/{order_id}")
async def find_order_by_id(order_id: int):
    # Find order
    order = await find_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail=f'Order not found with: {order_id}')
    
    return {"order": order}


# Update order detail by order id
@router.put("/orders/{order_id}")
async def update_order(order_id: int, payload: OrderUpdate):
    # Find order
    order = await find_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail=f'Order not found with: {order_id}')
    
    # Update order
    update_data = payload.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided for update.")
    
    query = orders.update().where(orders.c.id == order_id).values(**update_data)
    await database.execute(query)
    
    # Find update order
    updated_order = await find_order(order_id)  
    return {"message": "Order details order created.", "order": updated_order}


# Delete an order by order id
@router.delete("/orders/{order_id}")
async def delete_order(order_id: int):
    # Find order
    order = await find_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail=f'Order not found with: {order_id}')
    
    # Delete order
    query = orders.delete().where(orders.c.id == order_id)
    await database.execute(query)
    return {"message": "Order deleted successfully."}
