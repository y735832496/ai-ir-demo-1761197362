from fastapi import FastAPI
from routes import router as routes_router

app = FastAPI()

app.include_router(routes_router)

# utils.py
def util_function(data: str) -> str:
    """
    A utility function that processes the input data.
    
    Parameters:
    data (str): The input string to process.
    
    Returns:
    str: The processed string.
    """
    try:
        return data.upper()
    except Exception as e:
        raise ValueError(f"Error processing data: {e}")

# routes.py
from fastapi import APIRouter, HTTPException
from utils import util_function
from typing import Any

router = APIRouter()

@router.get("/process", response_model=Any)
def process_data(data: str) -> Any:
    """
    Process the input data using a utility function.
    
    Parameters:
    data (str): The input string to process.
    
    Returns:
    Any: The processed string or an error message.
    """
    try:
        return {"processed_data": util_function(data)}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))