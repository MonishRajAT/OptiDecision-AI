from sqlalchemy.orm import Session
from backend.database.models import Prediction
from typing import Optional

def create_prediction(
    db: Session,
    city_id: int,
    store_id: int,
    product_id: int,
    prediction: float,
    model_version: str
):
    """
    Save prediction into database.
    """

    record = Prediction(
        city_id=city_id,
        store_id=store_id,
        product_id=product_id,
        prediction=prediction,
        model_version=model_version
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    return record

def get_predictions(
    db: Session,
    limit: int = 20
):
    """
    Return latest predictions.
    """

    return (
        db.query(Prediction)
        .order_by(Prediction.created_at.desc())
        .limit(limit)
        .all()
    )

def get_prediction_by_id(
    db: Session,
    prediction_id: str
) -> Optional[Prediction]:
    """
    Get one prediction.
    """

    return (
        db.query(Prediction)
        .filter(Prediction.prediction_id == prediction_id)
        .first()
    )

def delete_prediction(
    db: Session,
    prediction_id: str
) -> bool:
    """
    Delete prediction.
    """

    prediction = get_prediction_by_id(
        db,
        prediction_id
    )

    if prediction is None:
        return False

    db.delete(prediction)
    db.commit()

    return True