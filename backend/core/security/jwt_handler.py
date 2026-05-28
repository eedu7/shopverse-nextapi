from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Literal
from uuid import uuid4

import jwt

TokenType = Literal["access", "refresh"]


class JWTHandler:
    def __init__(
        self,
        secret_key: str,
        algorithm: str,
        issuer: str,
        audience: str,
        leeway_seconds: int,
    ) -> None:

        self.secret_key: str = secret_key
        self.algorithm: str = algorithm
        self.issuer: str = issuer
        self.audience: str = audience
        self.leeway_seconds: int = leeway_seconds

    def encode(
        self,
        subject: str,
        token_type: TokenType,
        ttl: timedelta,
        extra_claims: Dict[str, Any] = {},
    ) -> str:
        now = datetime.now(tz=timezone.utc)
        exp = ttl + now

        payload = {
            "sub": subject,
            "type": token_type,
            "jti": str(uuid4()),
            "iat": now,
            "exp": exp,
            "iss": self.issuer,
            "aud": self.audience,
            **extra_claims,
        }

        return jwt.encode(payload, key=self.secret_key, algorithm=self.algorithm)
