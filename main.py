from fastapi import FastAPI
from routes import router as routes_router

app = FastAPI(title="ai-ir-demo")

app.include_router(routes_router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



# utils.py

def util_function(input_data: str) -> str:
    """Utility function that processes the input data.

    Args:
        input_data (str): The input data to process.

    Returns:
        str: The processed data.
    """
    return input_data.upper()



# routes.py

from fastapi import APIRouter
from utils import util_function
from typing import Any

router = APIRouter()

@router.get("/process", response_model=Any)
def process_data(input_data: str) -> Any:
    """Process the input data using a utility function.

    Args:
        input_data (str): The data to process.

    Returns:
        Any: The processed data.
    """
    try:
        return {"processed_data": util_function(input_data)}
    except Exception as e:
        return {"error": str(e)}