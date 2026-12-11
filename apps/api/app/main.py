import logging

from fastapi import FastAPI

from app import __version__
from app.config import settings
from app.logging import configure_logging
from app.routes import health

configure_logging(settings.log_level)
log = logging.getLogger("api")

app = FastAPI(title=settings.app_name, version=__version__)
app.include_router(health.router)


@app.on_event("startup")
def on_startup() -> None:
    log.info("api started", extra={"version": __version__, "environment": settings.environment})
