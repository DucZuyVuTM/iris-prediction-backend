import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import prediction


app = FastAPI(
    title="Iris Prediction API",
    description="Backend AI-powered flower species prediction for Web Developers.",
    version="1.0.0"
)

PRODUCTION_ORIGIN = os.getenv("PRODUCTION_ORIGIN", "http://localhost:5173")

origins = [
    PRODUCTION_ORIGIN
]

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(prediction.router)

@app.get("/")
async def root():
    return {
        "message": "Iris Prediction API",
        "docs": "/docs",
        "redoc": "/redoc"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
