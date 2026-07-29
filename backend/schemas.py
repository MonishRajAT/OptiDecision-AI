from datetime import date
from typing import List
from pydantic import BaseModel, Field
from datetime import datetime

class PredictionHistory(BaseModel):
    prediction_id: str
    city_id: int
    store_id: int
    product_id: int
    prediction: float
    model_version: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }

class PredictionRequest(BaseModel):
    """
    Request schema for sales prediction.
    """

    city_id: int = Field(..., ge=0)
    store_id: int = Field(..., ge=0)
    management_group_id: int = Field(..., ge=0)

    first_category_id: int = Field(..., ge=0)
    second_category_id: int = Field(..., ge=0)
    third_category_id: int = Field(..., ge=0)

    product_id: int = Field(..., ge=0)

    date: date

    stock_hour6_22_cnt: int = Field(..., ge=0)

    hours_stock_status: List[int] = Field(
        ...,
        description="Hourly stock status values used to compute stock availability features."
    )

    discount: float = Field(..., ge=0)

    holiday_flag: int = Field(..., ge=0, le=1)
    activity_flag: int = Field(..., ge=0, le=1)

    precpt: float
    avg_temperature: float
    avg_humidity: float
    avg_wind_level: float

class PredictionResponse(BaseModel):
    """
    Prediction response.
    """

    predicted_sale_amount: float
    model_version: str