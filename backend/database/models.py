import uuid
from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Integer, String
from backend.database.db import Base

class Prediction(Base):
    """
    Stores prediction history.
    """

    __tablename__ = "predictions"

    id = Column(Integer, primary_key=True, index=True)

    prediction_id = Column(
        String(36),
        unique=True,
        nullable=False,
        default=lambda: str(uuid.uuid4())
    )

    city_id = Column(Integer, nullable=False)
    store_id = Column(Integer, nullable=False)
    product_id = Column(Integer, nullable=False)

    prediction = Column(Float, nullable=False)

    model_version = Column(String(20), nullable=False)

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
        nullable=False
    )