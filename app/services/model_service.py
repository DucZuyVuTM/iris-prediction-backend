import joblib
from app.config import MODEL_PATH


class ModelService:
    def __init__(self):
        self.model = self._load_model()

    def _load_model(self):
        """Internal function to load the model"""
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"AI Model not found in: {MODEL_PATH}")
        
        # Load and return model
        return joblib.load(MODEL_PATH)

    def predict(self, features: list):
        # "features" is a list of flowers: [[...], [...]]
        predictions = self.model.predict(features)
        return predictions

# Initialize a shared instance (Singleton pattern)
model_service = ModelService()
