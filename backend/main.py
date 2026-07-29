from fastapi import FastAPI, HTTPException
from fastapi import Depends
from typing import List
from fastapi.middleware.cors import CORSMiddleware
from backend.core.config import settings
from backend.core.logger import logger
from backend.ml.predictor import model_service
from backend.schemas import PredictionRequest, PredictionResponse
from backend.database.db import Base, engine
from backend.database import models
from sqlalchemy.orm import Session
from backend.database.db import get_db
from backend.database.queries import create_prediction
from backend.database.queries import (
    create_prediction,
    get_predictions,
    get_prediction_by_id,
    delete_prediction
)
from backend.schemas import PredictionHistory

app = FastAPI(
    title=settings.APP_NAME,
    description="Enterprise Decision Intelligence Platform Powered by Machine Learning",
    version=settings.APP_VERSION
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    logger.info("Starting OptiDecision AI...")

    model_service.load()

    logger.info("Application started successfully.")

    Base.metadata.create_all(bind=engine)

    logger.info("Database tables created successfully.")

@app.get("/", tags=["Root"])
def root():
    logger.info("Root endpoint accessed.")

    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "status": "Running",
        "version": settings.APP_VERSION
    }

@app.get("/health", tags=["Health"])
def health():

    return {
        "status": "healthy",
        "model_loaded": model_service.is_loaded()
    }

@app.post(
    "/predict",
    response_model=PredictionResponse,
    tags=["Prediction"]
)
def predict(
    request: PredictionRequest,
    db: Session = Depends(get_db)
):

    prediction = model_service.predict(request)

    create_prediction(
        db=db,
        city_id=request.city_id,
        store_id=request.store_id,
        product_id=request.product_id,
        prediction=prediction,
        model_version=model_service.model_info["version"]
    )

    return PredictionResponse(
        predicted_sale_amount=prediction,
        model_version=model_service.model_info["version"]
    )

@app.get(
    "/predictions",
    response_model=List[PredictionHistory],
    tags=["History"]
)
def prediction_history(
    limit: int = 20,
    db: Session = Depends(get_db)
):

    return get_predictions(
        db=db,
        limit=limit
    )

@app.get(
    "/predictions/{prediction_id}",
    response_model=PredictionHistory,
    tags=["History"]
)
def prediction_details(
    prediction_id: str,
    db: Session = Depends(get_db)
):

    prediction = get_prediction_by_id(
        db,
        prediction_id
    )

    if prediction is None:
        raise HTTPException(
            status_code=404,
            detail="Prediction not found."
        )

    return prediction

@app.delete(
    "/predictions/{prediction_id}",
    tags=["History"]
)
def remove_prediction(
    prediction_id: str,
    db: Session = Depends(get_db)
):

    deleted = delete_prediction(
        db,
        prediction_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Prediction not found."
        )

    return {
        "message": "Prediction deleted successfully."
    }