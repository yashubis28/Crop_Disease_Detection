from contextlib import asynccontextmanager

from fastapi import FastAPI

try:
    from .database import create_tables
    from .router.analyse_image import router as analyze_image_router
except ImportError:
    from database import create_tables
    from router.analyse_image import router as analyze_image_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Create the database tables before serving requests, then yield to FastAPI."""
    create_tables()
    yield


app = FastAPI(
    title="AI powered Crop Disease Detection API",
    description="This API allows users to detect crop diseases using AI models. Users can upload images of crops, and the API will analyze the images to identify potential diseases and provide recommendations for treatment.",
    version="1.0.0",
    lifespan=lifespan,
)

@app.get("/")
async def root():
    """Return the API name, version, and a brief list of available endpoints."""
    return {
        "app":"AI powered Crop Disease Detection API",
        "version": "1.0.0",
        "endpoint": {
            "POST /analyze_image/analyze_image": "Upload one crop image for disease analysis.",
            "POST /analyze_image/analyse/image/multi": "Upload multiple crop images for batch analysis.",
            "GET /analyze_image/analyze_image": "List all saved image analyses.",
            "GET /analyze_image/analyze_image/{analyze_id}": "Retrieve one saved analysis.",
        },
    }

app.include_router(analyze_image_router)
