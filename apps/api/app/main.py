import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import __version__
from app.config import settings
from app.logging import configure_logging
from app.routes import health

configure_logging(settings.log_level)
log = logging.getLogger("api")


@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    log.info("api started", extra={"version": __version__, "environment": settings.environment})
    yield
    log.info("api stopped")


app = FastAPI(title=settings.app_name, version=__version__, lifespan=lifespan)
app.include_router(health.router)
