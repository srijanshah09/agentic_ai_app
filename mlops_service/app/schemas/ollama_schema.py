"""
This module defines the Pydantic schemas for the 'Item' resource.
"""
from pydantic import BaseModel
from typing import Optional

class OllamaRequest(BaseModel):
    """
    Schema for an Item.
    This is used for both request and response validation.
    """
    model: str
    prompt: str

    class Config:
        """
        Pydantic configuration for the schema.
        """
        json_schema_extra = {
            "example": {
                "model": "llama2",
                "prompt": "Tell me a joke about fastapi."
            }
        }

class OllamaResponse(BaseModel):
    """
    Schema for an Item.
    This is used for both request and response validation.
    """
    model: str
    response: str
    eval_count: Optional[int] = None
    eval_duration: Optional[int] = None

    class Config:
        """
        Pydantic configuration for the schema.
        """
        json_schema_extra = {
            "example": {
                "model": "Widget",
                "response": "A very useful widget.",
                "eval_count": 5,
                "eval_duration": 1234
            }
        }
