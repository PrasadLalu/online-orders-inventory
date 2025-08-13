from fastapi import APIRouter, status

from app.core.database import database
from app.models.products import products
from app.schemas.product import ProductCreate, ProductUpdate
from app.services.product import delete_product
import app.services.product as product_services


router = APIRouter()

# List all products
@router.get("/products")
async def list_products():
    return await product_services.list_products()

# Create new product
@router.post("/products", status_code=status.HTTP_201_CREATED)
async def create_product(product: ProductCreate):
    return await product_services.create_product(product)


# Find product by product id
@router.get("/products/{product_id}")
async def find_product_by_id(product_id: int):
    return await product_services.find_product_by_id(product_id)


# Update product by product id
@router.put("/products/{product_id}")
async def update_product(product_id: int, payload: ProductUpdate):
    return await product_services.update_product(product_id, payload)
    

# Delete product by product id
async def delete_product(product_id: int):
    await product_services.delete_product(delete_product)
