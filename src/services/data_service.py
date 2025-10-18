import requests
from src.config import settings
from src.logger import get_logger

logger = get_logger(__name__)

def fetch_data():
    """Fetch data from a remote API."""
    try:
        response = requests.get(settings.API_URL)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        logger.error(f"Error fetching data: {e}")
        return None
