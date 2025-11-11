from fastapi import FastAPI
from app.api.handlers import router as analysis_router
import logging


app = FastAPI()
app.include_router(analysis_router)

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

