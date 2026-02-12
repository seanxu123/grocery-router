from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class Store(SQLModel, table=True):
    __tablename__ = "stores" 
    store_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    brand: str

class Item(SQLModel, table=True):
    __tablename__ = "items"
    item_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    category: str

class Price(SQLModel, table=True):
    __tablename__ = "prices"
    price_id: Optional[int] = Field(default=None, primary_key=True)
    item_id: int = Field(foreign_key="items.item_id")
    store_id: int = Field(foreign_key="stores.store_id")
    price: float