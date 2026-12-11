from typing import Any
from uuid import UUID

import httpx
from fastapi import HTTPException, status

from app.core.config import settings


class AuthServiceClient:
    """HTTP client for communicating with khmerOneDigital-auth-service."""

    def __init__(self, base_url: str | None = None, timeout: float = 10.0) -> None:
        self.base_url = (base_url or settings.AUTH_SERVICE_URL).rstrip("/")
        self.timeout = timeout

    async def register_account(
        self,
        email: str,
        password: str,
        company_code: str,
        username: str | None = None,
        phone_number: str | None = None,
        role_id: UUID | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "email": email,
            "password": password,
            "company_code": company_code,
        }
        if username is not None:
            payload["username"] = username
        if phone_number is not None:
            payload["phone_number"] = phone_number
        if role_id is not None:
            payload["role_id"] = str(role_id)

        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(f"{self.base_url}/api/v1/auth/register", json=payload)
            if response.is_error:
                raise HTTPException(
                    status_code=response.status_code,
                    detail=response.json().get("detail", "Auth service registration failed."),
                )
            return response.json()

    async def get_account(self, account_id: UUID, bearer_token: str) -> dict[str, Any]:
        headers = {"Authorization": f"Bearer {bearer_token}"}
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(
                f"{self.base_url}/api/v1/auth/accounts/{account_id}",
                headers=headers,
            )
            if response.is_error:
                raise HTTPException(
                    status_code=status.HTTP_502_BAD_GATEWAY if response.status_code >= 500 else response.status_code,
                    detail=response.json().get("detail", "Failed to fetch account from auth service."),
                )
            return response.json()
