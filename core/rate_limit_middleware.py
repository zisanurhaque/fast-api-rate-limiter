from starlette.middleware.base import BaseHTTPMiddleware
from fastapi import Request, HTTPException
from core.limiter import check_rate_limit, RATE_LIMIT
from core.auth import is_valid_api_key
from starlette.responses import JSONResponse

class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request:Request, call_next):
        if not request.url.path.startswith("/api"):
            return await call_next(request)
        
        api_key = request.headers.get("X-API-Key")
        if not api_key:
            return JSONResponse(status_code=401, content={"detail":"Missing API Key"})
        
        if not is_valid_api_key(api_key):
            return JSONResponse(status_code=401, content={"detail":"Invalid API Key"})
        
        allowed, used, reset = check_rate_limit(api_key)

        if not allowed:
            return JSONResponse(
                status_code=429,
                content={"detail":"Rate limit exceeded"},
                headers={
                    "X-RateLimit-Limit": str(RATE_LIMIT),
                    "X-RateLimit-Remaining": "0",
                    "X-RateLimit-Reset": str(reset)
                }
            )
        
        response = await call_next(request)
        response.headers["X-RateLimit-Limit"] = str(RATE_LIMIT)
        response.headers['X-RateLimit-Remaining'] = str(max(0, 5 - used))
        response.headers['X-RateLimit-Reset'] = str(reset)

        return response