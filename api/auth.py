
import os
import secrets

from fastapi import HTTPException, Security, status
from fastapi.security import APIKeyHeader



API_KEY = os.environ["API_KEY"]  # never hardcode the key in source
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)



def verify_api_key(key: str | None = Security(api_key_header)) -> str:
    # compare_digest avoids timing attacks
    if key is None or not secrets.compare_digest(key, API_KEY):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )
    return key