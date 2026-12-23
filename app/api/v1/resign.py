from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, require_permission
from app.domain.resign.schema import (
    ResignCreateRequest,
    ResignResponse,
    ResignReviewRequest,
    ResignUpdateRequest,
)
from app.modules.organization import get_company_code
from app.repositories.employee_repository import EmployeeRepository
from app.repositories.resign_repository import ResignRepository
from app.repositories.setting_repository import (
    ResignStatusRepository,
    ResignTypeRepository,
)
from app.services.resign_service import ResignService

router = APIRouter(prefix="/resigns", tags=["resigns"])


def get_resign_service(db: AsyncSession = Depends(get_db)) -> ResignService:
    return ResignService(
        repo=ResignRepository(db),
        employee_repo=EmployeeRepository(db),
        resign_type_repo=ResignTypeRepository(db),
        resign_status_repo=ResignStatusRepository(db),
    )


@router.get("", response_model=ApiResponse[list[ResignResponse]], dependencies=[Depends(require_permission("resign.read"))])
async def list_resigns(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    employee_id: UUID | None = Query(default=None),
    resign_type_id: UUID | None = Query(default=None),
    resign_status_id: UUID | None = Query(default=None),
    blacklist: bool | None = Query(default=None),
    search: str | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: ResignService = Depends(get_resign_service),
) -> ApiResponse[list[ResignResponse]]:
    items = await service.list_resigns(
        skip=skip,
        limit=limit,
        employee_id=employee_id,
        resign_type_id=resign_type_id,
        resign_status_id=resign_status_id,
        blacklist=blacklist,
        search=search,
        company_code=company_code,
    )
    return success_response(data=items, message="Resign records retrieved successfully.")


@router.get("/{resign_id}", response_model=ApiResponse[ResignResponse], dependencies=[Depends(require_permission("resign.read"))])
async def get_resign(
    resign_id: UUID,
    service: ResignService = Depends(get_resign_service),
) -> ApiResponse[ResignResponse]:
    item = await service.get_resign(resign_id)
    return success_response(data=item, message="Resign record retrieved successfully.")


@router.post("", response_model=ApiResponse[ResignResponse], status_code=status.HTTP_201_CREATED)
async def create_resign(
    payload: ResignCreateRequest,
    token: TokenPayload = Depends(require_permission("resign.create")),
    company_code: str | None = Depends(get_company_code),
    service: ResignService = Depends(get_resign_service),
) -> ApiResponse[ResignResponse]:
    item = await service.create_resign(
        payload,
        create_by=token.sub,
        company_code=company_code or token.company_code,
    )
    return success_response(data=item, message="Resign record created successfully.")


@router.patch("/{resign_id}", response_model=ApiResponse[ResignResponse], dependencies=[Depends(require_permission("resign.update"))])
async def update_resign(
    resign_id: UUID,
    payload: ResignUpdateRequest,
    service: ResignService = Depends(get_resign_service),
) -> ApiResponse[ResignResponse]:
    item = await service.update_resign(resign_id, payload)
    return success_response(data=item, message="Resign record updated successfully.")


@router.post("/{resign_id}/review", response_model=ApiResponse[ResignResponse])
async def review_resign(
    resign_id: UUID,
    payload: ResignReviewRequest,
    token: TokenPayload = Depends(require_permission("resign.update")),
    service: ResignService = Depends(get_resign_service),
) -> ApiResponse[ResignResponse]:
    item = await service.review_resign(resign_id, payload, reviewed_by=token.sub)
    return success_response(data=item, message="Resign record reviewed successfully.")


@router.delete("/{resign_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(require_permission("resign.delete"))])
async def delete_resign(
    resign_id: UUID,
    service: ResignService = Depends(get_resign_service),
) -> None:
    await service.delete_resign(resign_id)
