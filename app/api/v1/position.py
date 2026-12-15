from uuid import UUID

from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.response import ApiResponse, success_response
from app.core.security import TokenPayload, require_permission
from app.domain.position.schema import (
    PositionCreateRequest,
    PositionResponse,
    PositionUpdateRequest,
)
from app.modules.organization import get_company_code
from app.repositories.position_repository import PositionRepository
from app.services.position_service import PositionService

router = APIRouter(prefix="/positions", tags=["positions"])


def get_position_service(db: AsyncSession = Depends(get_db)) -> PositionService:
    return PositionService(PositionRepository(db))


@router.get(
    "",
    response_model=ApiResponse[list[PositionResponse]],
    dependencies=[Depends(require_permission("position.read"))],
)
async def list_positions(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=500),
    is_active: bool | None = Query(default=None),
    company_code: str | None = Depends(get_company_code),
    service: PositionService = Depends(get_position_service),
) -> ApiResponse[list[PositionResponse]]:
    positions = await service.list_positions(
        skip=skip,
        limit=limit,
        is_active=is_active,
        company_code=company_code,
    )
    return success_response(data=positions, message="Positions retrieved successfully.")


@router.get(
    "/{position_id}",
    response_model=ApiResponse[PositionResponse],
    dependencies=[Depends(require_permission("position.read"))],
)
async def get_position(
    position_id: UUID,
    service: PositionService = Depends(get_position_service),
) -> ApiResponse[PositionResponse]:
    position = await service.get_position(position_id)
    return success_response(data=position, message="Position retrieved successfully.")


@router.post(
    "",
    response_model=ApiResponse[PositionResponse],
    status_code=status.HTTP_201_CREATED,
)
async def create_position(
    payload: PositionCreateRequest,
    token: TokenPayload = Depends(require_permission("position.create")),
    service: PositionService = Depends(get_position_service),
) -> ApiResponse[PositionResponse]:
    position = await service.create_position(
        payload,
        create_by=token.sub,
        company_code=token.company_code,
    )
    return success_response(data=position, message="Position created successfully.")


@router.patch(
    "/{position_id}",
    response_model=ApiResponse[PositionResponse],
    dependencies=[Depends(require_permission("position.update"))],
)
async def update_position(
    position_id: UUID,
    payload: PositionUpdateRequest,
    service: PositionService = Depends(get_position_service),
) -> ApiResponse[PositionResponse]:
    position = await service.update_position(position_id, payload)
    return success_response(data=position, message="Position updated successfully.")


@router.delete(
    "/{position_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(require_permission("position.delete"))],
)
async def delete_position(
    position_id: UUID,
    service: PositionService = Depends(get_position_service),
) -> None:
    await service.delete_position(position_id)
