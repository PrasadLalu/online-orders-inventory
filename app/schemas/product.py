from typing import Optional
from pydantic import BaseModel, constr, confloat, conint


class ProductCreate(BaseModel):
    sku: constr(strip_whitespace=True, min_length=5)
    name: constr(strip_whitespace=True, min_length=2)
    price: confloat(gt=0)
    stock: conint(ge=0) = 0


class ProductUpdate(BaseModel):
    sku: Optional[constr(strip_whitespace=True, min_length=5)] = None
    name: Optional[constr(strip_whitespace=True, min_length=2)] = None
    price: Optional[confloat(gt=0)] = None
    stock: Optional[conint(ge=0)] = None
