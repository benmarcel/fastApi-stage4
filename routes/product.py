from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlmodel import Session, select
from database import get_session
from model.product import Product, ProductCreate, ProductRead, ProductUpdate

router = APIRouter(prefix = "/products", tags=["Prodcuts"])
session_dependency = Annotated[Session, Depends(get_session)] # this injects the session into each endpoint function that requires it. The session is created and closed automatically for each request, ensuring that database connections are managed efficiently and safely.

#POST /products - Creates a new product
@router.post("/", response_model = ProductRead, status_code= status.HTTP_201_CREATED)
def create_product(new_product: ProductCreate, session: session_dependency):
   product = Product.model_validate(new_product)
   session.add(product)
   session.commit()
   session.refresh(product)
   return product
# GET /products - Gets a paginated list of products
@router.get("/", response_model=list[ProductRead])
def get_all_products(session: session_dependency, page: Annotated[int, Query(ge=1)] =1, limit: Annotated[int, Query(ge=1, le=50)] =50):
   offset = (page - 1) * limit
   db_query = select(Product).offset(offset).limit(limit)
   products = session.exec(db_query).all()
   return products
# GET /products/{product_id} - Gets a product by ID
@router.get("/{product_id}", response_model=ProductRead)
def get_product_by_id(product_id: int, session: session_dependency):
   product = session.get(Product, product_id)
   if product is None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
   return product
# PUT /products/{product_id} - Updates a product
@router.put("/{product_id}", response_model=ProductRead)
def update_product( product_id: int,  payload: ProductUpdate, session: session_dependency):
    product = session.get(Product, product_id)
    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail="Product not found"
        )

    update_data = payload.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(product, key, value)
    session.add(product)
    session.commit()
    session.refresh(product)
    
    return product
# DELETE /products/{product_id} - Deletes a product
@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, session: session_dependency):
    product = session.get(Product, product_id)
    if product is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    session.delete(product)
    session.commit()