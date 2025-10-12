"""
This module defines the Pydantic schemas for the 'Item' resource.
"""
from pydantic import BaseModel
from typing import Optional


class ItemSchema(BaseModel):
    """
    Schema for an Item.
    This is used for both request and response validation.
    """
    name: str
    description: Optional[str] = None

    class Config:
        """
        Pydantic configuration for the schema.
        """
        json_schema_extra = {
            "example": {
                "name": "Widget",
                "description": "A very useful widget."
            }
        }
