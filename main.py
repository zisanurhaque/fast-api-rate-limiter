from fastapi import FastAPI
from fastapi.security import APIKeyHeader
from api.routes import router
from core.rate_limit_middleware import RateLimitMiddleware

api_key_scheme = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)

app = FastAPI(
    title="FastAPI Rate Limiter",
    description="Production-style middleware-based rate limiting service",
    version="1.0.0"
)

app.add_middleware(RateLimitMiddleware)
app.include_router(router)