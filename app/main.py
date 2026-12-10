from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI

import app.domain  # noqa: F401
from app.api.v1 import department, employee
from app.core.config import settings
from app.core.database import close_db, init_db
from app.core.security import TokenPayload, get_current_token


def _async_db_url(url: str) -> str:
    if url.startswith("postgres://"):
        return url.replace("postgres://", "postgresql+asyncpg://", 1)
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+asyncpg://", 1)
    return url


@asynccontextmanager
async def lifespan(_: FastAPI):
    await init_db(_async_db_url(settings.DATABASE_URL))
    try:
        yield
    finally:
        await close_db()


app = FastAPI(title=settings.APP_NAME, lifespan=lifespan)

app.include_router(department.router)
app.include_router(employee.router)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Basic service health check endpoint."""
    return {"status": "ok"}


@app.get("/")
def read_root() -> dict[str, str]:
    """Root endpoint."""
    return {"message": "Hello from KhmerOneDigital Core Service!"}


@app.get("/api/v1/me")
def get_me(token: TokenPayload = Depends(get_current_token)) -> TokenPayload:
    """Verify JWT issued by auth-service and return decoded claims."""
    return token
