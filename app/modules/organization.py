from fastapi import Depends, HTTPException, status

from app.core.security import TokenPayload, get_current_token


def get_company_code(token: TokenPayload = Depends(get_current_token)) -> str | None:
    """Return company_code from the validated JWT token (or None if absent)."""
    return token.company_code


def require_company_code(token: TokenPayload = Depends(get_current_token)) -> str:
    """Ensure the authenticated token carries a company_code claim."""
    if not token.company_code:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Token does not contain a company_code.",
        )
    return token.company_code
