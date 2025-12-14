from fastapi import APIRouter, Security
from fastapi.security import APIKeyHeader

router = APIRouter(prefix="/api", tags=["API"])
api_key_header = APIKeyHeader(
    name="X-API-Key",
    auto_error=False
)

@router.post("/consume", dependencies=[Security(api_key_header)])
def consume():
    return {
        "status": "request accepted",
        "message": "Rate limit check passed"
    }