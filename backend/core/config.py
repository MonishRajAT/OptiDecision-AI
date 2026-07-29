from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

class Settings:
    APP_NAME = os.getenv("APP_NAME")
    APP_VERSION = os.getenv("APP_VERSION")
    ENVIRONMENT = os.getenv("ENVIRONMENT")

    HOST = os.getenv("HOST")
    PORT = int(os.getenv("PORT"))

    DB_HOST = os.getenv("DB_HOST")
    DB_PORT = int(os.getenv("DB_PORT"))
    DB_NAME = os.getenv("DB_NAME")
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")

    DATABASE_URL = (
        f"postgresql://{DB_USER}:{DB_PASSWORD}"
        f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    MODEL_PATH = os.getenv("MODEL_PATH")
    PREPROCESSOR_PATH = os.getenv("PREPROCESSOR_PATH")
    MODEL_INFO_PATH = os.getenv("MODEL_INFO_PATH")


settings = Settings()