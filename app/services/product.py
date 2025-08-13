from fastapi import HTTPException

from app.core.database import database
from app.models.products import products
from app.schemas.product import ProductCreate, ProductUpdate


params = {"id": None, "sku": None}

async def find_product(params: dict):
    if params["id"]:
        query = products.select().where(products.c.id == params["id"])
        return await database.fetch_one(query)
    if params["sku"]:
        query = products.select().where(products.c.sku == params["sku"])
        return await database.fetch_one(query)


async def list_products():
    data = await database.fetch_all(products.select())
    return {"products": data}


async def create_product(product: ProductCreate):
    # Check existing product
    params['id'] = None
    params["sku"] = product.sku
    existing_product = await find_product(params)
    if existing_product:
        raise HTTPException(status_code=409, detail="Product already created.")
    
    # Create new product
    query = products.insert().values(
        sku=product.sku, 
        name=product.name, 
        price=product.price, 
        stock=product.stock
    )
    id = await database.execute(query)
    
    # Find newly created product
    params["id"] = id
    data = await find_product(params)
    return {"message": "Product created", "product": data}


async def find_product_by_id(product_id: int):
    params["id"] = product_id
    # Find product
    product = await find_product(params)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product not found with id:{product_id}.")
    return {"product": product}


async def update_product(product_id: int, payload: ProductUpdate):
    # Fetch existing product
    params["id"] = product_id
    product = await find_product(params)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product not found with id:{product_id}.")
    
    # Create dict of only provided fields
    update_data = payload.model_dump(exclude_unset=True)
    if not update_data:
        raise HTTPException(status_code=400, detail="No fields provided for update.")

    # Update product details
    query = (
        products.update()
        .where(products.c.id == product_id)
        .values(**update_data)
    )
    await database.execute(query)
    
    # Fetch updated product details
    params["id"] = product_id
    updated_product = await find_product(params)
    return {"message": "Product details updated successfully", "product": updated_product}


async def delete_product(product_id: int):
    # Find product
    query = products.select().where(products.c.id == product_id)
    product = await database.fetch_one(query)
    if not product:
        raise HTTPException(status_code=404, detail=f"Product not found with id:{product_id}.")
    
    # Delete product
    query = products.delete().where(products.c.id == product_id)
    await database.execute(query)
    return {"message": "Product deleted successfully"}
