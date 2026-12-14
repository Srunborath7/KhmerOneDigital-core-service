from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.enum import AccountRole
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, get_current_token, require_roles
from app.domain.company.schema import (
    CompanyCreateRequest,
    CompanyResponse,
    CompanyUpdateRequest,
)
from app.modules.organization import get_company_code
from app.repositories.company_repository import CompanyRepository
from app.services.company_service import CompanyService

router = APIRouter(prefix="/companies", tags=["companies"])


def get_company_service(db: AsyncSession = Depends(get_db)) -> CompanyService:
    return CompanyService(CompanyRepository(db))


@router.post("", response_model=ApiResponse[CompanyResponse], status_code=status.HTTP_201_CREATED)
async def create_company(
    payload: CompanyCreateRequest,
    token: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: CompanyService = Depends(get_company_service),
) -> ApiResponse[CompanyResponse]:
    company = await service.create_company(
        payload,
        create_by=token.sub,
        company_code=token.company_code,
    )
    return success_response(data=company, message="Company created successfully.")


@router.get("", response_model=ApiResponse[list[CompanyResponse]])
async def list_companies(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: CompanyService = Depends(get_company_service),
) -> ApiResponse[list[CompanyResponse]]:
    companies = await service.list_companies(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=companies, message="Companies retrieved successfully.")


@router.get("/{company_id}", response_model=ApiResponse[CompanyResponse])
async def get_company(
    company_id: UUID,
    _: TokenPayload = Depends(get_current_token),
    service: CompanyService = Depends(get_company_service),
) -> ApiResponse[CompanyResponse]:
    company = await service.get_company(company_id)
    return success_response(data=company, message="Company retrieved successfully.")


@router.patch("/{company_id}", response_model=ApiResponse[CompanyResponse])
async def update_company(
    company_id: UUID,
    payload: CompanyUpdateRequest,
    _: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: CompanyService = Depends(get_company_service),
) -> ApiResponse[CompanyResponse]:
    company = await service.update_company(company_id, payload)
    return success_response(data=company, message="Company updated successfully.")


@router.delete("/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_company(
    company_id: UUID,
    _: TokenPayload = Depends(require_roles(AccountRole.ADMIN, AccountRole.SUPER_ADMIN)),
    service: CompanyService = Depends(get_company_service),
) -> None:
    await service.delete_company(company_id)
