import pandas as pd
from backend.schemas import PredictionRequest

class FeatureEngineer:
    """
    Responsible for converting business inputs
    into model-ready features.
    """

    @staticmethod
    def prepare_features(request: PredictionRequest) -> pd.DataFrame:
        """
        Generate the exact feature set used during training.
        """

        stock_availability_hours = sum(request.hours_stock_status)

        stock_availability_ratio = (
            stock_availability_hours / len(request.hours_stock_status)
            if request.hours_stock_status
            else 0
        )

        request_date = pd.to_datetime(request.date)

        features = pd.DataFrame([{
            "city_id": request.city_id,
            "store_id": request.store_id,
            "management_group_id": request.management_group_id,
            "first_category_id": request.first_category_id,
            "second_category_id": request.second_category_id,
            "third_category_id": request.third_category_id,
            "product_id": request.product_id,
            "stock_hour6_22_cnt": request.stock_hour6_22_cnt,
            "discount": request.discount,
            "holiday_flag": request.holiday_flag,
            "activity_flag": request.activity_flag,
            "precpt": request.precpt,
            "avg_temperature": request.avg_temperature,
            "avg_humidity": request.avg_humidity,
            "avg_wind_level": request.avg_wind_level,
            "stock_availability_hours": stock_availability_hours,
            "stock_availability_ratio": stock_availability_ratio,
            "year": request_date.year,
            "month": request_date.month,
            "day": request_date.day,
            "day_of_week": request_date.dayofweek,
            "week_of_year": int(request_date.isocalendar().week)
        }])

        return features