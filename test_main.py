from fastapi import FastAPI

app = FastAPI()

from ai_ir_demo.routes import router as routes_router

@app.get("/")
def read_root() -> str:
    """Root endpoint to check the server is running."""
    return "Hello World"

app.include_router(routes_router, prefix="/api")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)



# ai_ir_demo/main.py

from fastapi import FastAPI

app = FastAPI()

from .routes import router as routes_router

@app.get("/")
def read_root() -> str:
    """Root endpoint to check the server is running."""
    return "Hello from main module"



# ai_ir_demo/utils.py

def util_function() -> str:
    """Utility function example."""
    return "Utility function has been called"



# ai_ir_demo/routes.py

from fastapi import APIRouter
from ai_ir_demo.utils import util_function

router = APIRouter()

@router.get("/util")
def util_endpoint() -> str:
    """Endpoint to demonstrate utility function."""
    return util_function()