import json
import pandas as pd
from backend.schemas import PredictionRequest
import joblib
from backend.core.config import settings
from backend.core.logger import logger
from backend.ml.feature_engineering import FeatureEngineer

class ModelService:
    """
    Handles loading and accessing ML artifacts.
    """

    def __init__(self):
        self.model = None
        self.preprocessor = None
        self.model_info = None

    def predict(self, request: PredictionRequest) -> float:
        """
        Predict sales amount.
        """

        features = FeatureEngineer.prepare_features(request)

        transformed = self.preprocessor.transform(features)

        prediction = self.model.predict(transformed)[0]

        return round(float(prediction), 4)

    def load(self):
        """
        Load all ML artifacts into memory.
        """

        logger.info("Loading ML artifacts...")

        self.model = joblib.load(settings.MODEL_PATH)
        self.preprocessor = joblib.load(settings.PREPROCESSOR_PATH)

        with open(settings.MODEL_INFO_PATH, "r") as file:
            self.model_info = json.load(file)

        logger.info("ML artifacts loaded successfully.")

    def is_loaded(self):
        return (
            self.model is not None
            and self.preprocessor is not None
            and self.model_info is not None
        )

model_service = ModelService()