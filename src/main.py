from fastapi import FastAPI
from src.services.user_service import get_random_user
from src.logger import get_logger
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    logger.info("fetching random /")
    return {"message": "Welcome to my API!"}


app = FastAPI(title="User API", version="1.0")
logger = get_logger(__name__)

@app.get("/user", tags=["users"])
async def user():
    logger.info("Fetching random user...")
    user = get_random_user()
    return {"status": "success", "data": user}
@app.get("/mike", tags = ["mike"])
async def mike():
    logger.info("fetching random mike ...") 
    mike = get_random_user()
    return{"ritajosephine":"learning", "data":mike}