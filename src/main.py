from src.config import settings
from src.logger import get_logger
from src.services.data_service import fetch_data

logger = get_logger(__name__)

def main():
    logger.info("Application starting...")
    data = fetch_data()
    logger.info(f"Fetched data: {data}")
    logger.info("Application finished successfully.")

if __name__ == "__main__":
    main()
