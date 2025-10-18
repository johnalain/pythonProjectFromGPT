import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DEBUG = os.getenv("DEBUG", "false").lower() == "true"
    RANDOM_USER_API = os.getenv("RANDOM_USER_API", "https://randomuser.me/api")

settings = Settings()
