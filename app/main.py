from fastapi import FastAPI

from app.api.routes import router
from app.api.upload import router as upload_router
from app.api.health import router as health_router
from app.core.config import settings
from app.core.logging import setup_logging

setup_logging()

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
)

app.include_router(router)
app.include_router(health_router)
app.include_router(upload_router)