import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    APP_NAME = "MyProject"
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    API_URL = os.getenv("API_URL", "https://api.example.com")

settings = Settings()
