from uuid import UUID
from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.modules.organization import get_company_code
from app.core.enum import AccountRole
from app.core.security import TokenPayload, get_current_token, require_permission
from app.core.response import ApiResponse, success_response
from app.domain.branch.schema import BranchResponse, BranchCreateRequest, BranchUpdateRequest
from app.services.branch_service import BranchService
from app.repositories.branch_repository import BranchRepository


router = APIRouter(prefix="/branches", tags=["branches"])

def get_branch_service(db:AsyncSession = Depends(get_db)) -> BranchService:
    return BranchService(BranchRepository(db))

@router.get("", response_model=ApiResponse[list[BranchResponse]], dependencies=[Depends(require_permission("branch.read"))])
async def list_branches(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: BranchService = Depends(get_branch_service),
) -> ApiResponse[list[BranchResponse]]:
    companies = await service.list_companies(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=companies, message="Branches retrieved successfully.")


@router.get("/{branch_id}", response_model=ApiResponse[BranchResponse], dependencies=[Depends(require_permission("branch.read"))])
async def get_branch(
    branch_id: UUID,
    _: TokenPayload = Depends(get_current_token),
    service: BranchService = Depends(get_branch_service)
) -> ApiResponse[BranchResponse]:
    branch = await service.get_branch(branch_id)
    return success_response(data=branch, message="Branch retrieved successfully.")


@router.post("", response_model=ApiResponse[BranchResponse], status_code=status.HTTP_201_CREATED)
async def create_branch(
    payload: BranchCreateRequest,
    token: TokenPayload = Depends(require_permission("branch.create")),
    service: BranchService = Depends(get_branch_service),
) -> ApiResponse[BranchResponse]:
    branch = await service.create_branch(
    payload,
    create_by=token.sub,
    company_code=token.company_code,
    )
    return success_response(data=branch, message="Branches created successfully.")


@router.patch("/{branch_id}", response_model=ApiResponse[BranchResponse], dependencies=[Depends(require_permission("branch.update"))])
async def update_branch(
    branch_id: UUID,
    payload: BranchUpdateRequest,
    service: BranchService = Depends(get_branch_service),
) -> ApiResponse[BranchResponse]:
    branch = await service.update_branch(branch_id, payload)
    return success_response(data=branch, message="Branch updated successfully.")


@router.delete("/{branch_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("branch.delete"))])
async def delete_branch(
    branch_id: UUID,
    service: BranchService = Depends(get_branch_service),
) -> None:
    await service.delete_branch(branch_id)

    
