from fastapi import APIRouter, HTTPException
from typing import List
from app.models import FlowerData
from app.services.model_service import model_service


router = APIRouter(prefix="/api/predict", tags=["AI Prediction"])

# The API takes a list of flowers as input.
@router.post("/")
async def predict_flowers(flowers: List[FlowerData]):
    try:
        # Convert data from Pydantic into a 2D array that AI can understand.
        input_data = [
            [f.sepal_length, f.sepal_width, f.petal_length, f.petal_width] 
            for f in flowers
        ]
        
        # Prediction.
        results = model_service.predict(input_data)
        
        # Map the numerical result (0, 1, 2) to the flower species name.
        target_names = ["setosa", "versicolor", "virginica"]
        final_results = [target_names[r] for r in results]
        
        return {"predictions": final_results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
