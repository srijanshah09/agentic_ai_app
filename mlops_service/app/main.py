"""
This is the main entry point for the FastAPI microservice.
It initializes the FastAPI application and includes the API routers.
"""

from fastapi import FastAPI
from app.routers.v1 import items, generate_completions

# Initialize the FastAPI application
app = FastAPI(
    title="FastAPI Microservice Example",
    description="A simple microservice demonstrating a clean project structure.",
    version="1.0.0",
)

# Include the API routers from the app/routers directory
app.include_router(items.router, prefix="/api/v1", tags=["items"])
app.include_router(generate_completions.router, prefix="/api/v1", tags=["generate_completions"])

@app.get("/", tags=["root"])
async def read_root():
    """
    Root endpoint for the API.
    """
    return {"message": "Welcome to the FastAPI Microservice!"}