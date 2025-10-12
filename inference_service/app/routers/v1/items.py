"""
This module defines the API endpoints for managing items.
It uses FastAPI's APIRouter to create modular routes.
"""

from fastapi import APIRouter
from typing import List
from app.schemas.item_schema import ItemSchema

router = APIRouter()

# A simple in-memory "database" for demonstration purposes
fake_items_db = [
    {"item_id": 1, "name": "Foo", "description": "A wonderful item."},
    {"item_id": 2, "name": "Bar", "description": "Another fantastic item."},
    {"item_id": 3, "name": "Baz", "description": "The best item of all."},
]


@router.get("/items", response_model=List[ItemSchema])
async def read_items():
    """
    Retrieve all items from the database.
    """
    return fake_items_db

