import logging
from fastapi import FastAPI
from prometheus_client import make_asgi_app
from app.api.handlers import router as analysis_router


app = FastAPI()
app.include_router(analysis_router)
app.mount("/metrics", make_asgi_app())

logging.basicConfig(
    level=logging.INFO, 
    format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)

