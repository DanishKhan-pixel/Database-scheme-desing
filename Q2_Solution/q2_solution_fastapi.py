from sqlalchemy.orm import joinedload, selectinload
from sqlalchemy import select
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from .database import session
from .models import Customer, Order, OrderItem, Product, Category

# ==========================================
# 1. THE SQLAlchemy QUERY (FastAPI Optimized)
# ==========================================
def get_optimized_customers():
    """
    Reduces the N+1 problem to exactly 3 SQL queries using selectinload and joinedload.
    1. Loads Customers
    2. Loads Orders
    3. Loads OrderItems (joined with Product + Category)
    """
    stmt = select(Customer).options(
        # selectinload handles 1-to-N relationships efficiently via IN clauses
        selectinload(Customer.orders).options(
            selectinload(Order.order_items).options(
                # joinedload handles N-to-1 relationships efficiently via JOINs
                joinedload(OrderItem.product).joinedload(Product.category)
            )
        )
    )
    customers = session.execute(stmt).scalars().all()
    return customers

# ==========================================
# 2. THE Pydantic SCHEMAS (FastAPI)
# ==========================================

class CategorySchema(BaseModel):
    id: int
    name: str
    description: Optional[str]

    class Config:
        from_attributes = True # Replaces orm_mode=True in Pydantic V2

class ProductSchema(BaseModel):
    id: int
    name: str
    price: float
    category: CategorySchema # Nested

    class Config:
        from_attributes = True

class OrderItemSchema(BaseModel):
    id: int
    quantity: int
    price: float
    product: ProductSchema # Nested

    class Config:
        from_attributes = True

class OrderSchema(BaseModel):
    id: int
    status: str
    total_amount: float
    created_at: datetime
    order_items: List[OrderItemSchema] = [] # Nested

    class Config:
        from_attributes = True

class CustomerSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    created_at: datetime
    orders: List[OrderSchema] = [] # Nested

    class Config:
        from_attributes = True
