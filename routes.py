from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root() -> str:
    """Root endpoint to check the API is running."""
    return "Hello World"

@app.get("/about")
def read_about() -> str:
    """About endpoint to provide information about the API."""
    return "This is the about page of the ai-ir-demo project"