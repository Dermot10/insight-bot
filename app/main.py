from fastapi import FastAPI
from prometheus_client import make_asgi_app
from app.api.handlers import router as analysis_router


app = FastAPI()
app.include_router(analysis_router)
app.mount("/metrics", make_asgi_app())

