import requests
from src.config import settings
from src.logger import get_logger
from src.models.user_model import User

logger = get_logger(__name__)

def get_random_user():
    try:
        response = requests.get(settings.RANDOM_USER_API)
        response.raise_for_status()
        result = response.json()["results"][0]
        user = User(
            
            first_name=result["name"]["first"],
            last_name=result["name"]["last"],
            email=result["email"],
            country=result["location"]["country"],
        )
        return user.model_dump()
    except Exception as e:
        logger.error(f"Error fetching user: {e}")
        return {"error": "Failed to fetch user"}
