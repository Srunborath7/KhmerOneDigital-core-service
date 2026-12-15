from uuid import UUID

from app.core.exception import ConflictException, NotFoundException
from app.domain.position.model import Position
from app.domain.position.schema import PositionCreateRequest, PositionUpdateRequest
from app.repositories.position_repository import PositionRepository
from app.services.base.base_service import BaseService


class PositionService(BaseService[Position, PositionRepository]):
    """Business logic for Position management."""

    def __init__(self, repo: PositionRepository) -> None:
        super().__init__(repo, entity_name="Position")

    async def get_position(self, position_id: UUID) -> Position:
        position = await self.repo.get_active_by_id(position_id)
        if position is None:
            raise NotFoundException("Position not found.")
        return position

    async def list_positions(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Position]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )

    async def create_position(
        self,
        payload: PositionCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Position:
        if await self.repo.get_by_name(payload.name, company_code=company_code) is not None:
            raise ConflictException("Position name already exists.")
        data = payload.model_dump()
        data["create_by"] = create_by
        data["company_code"] = company_code
        position = Position(**data)
        return await self.repo.create(position)

    async def update_position(self, position_id: UUID, payload: PositionUpdateRequest) -> Position:
        position = await self.get_position(position_id)
        data = payload.model_dump(exclude_unset=True)

        if "name" in data and data["name"] is not None and data["name"] != position.name:
            if (
                await self.repo.get_by_name(data["name"], company_code=position.company_code)
                is not None
            ):
                raise ConflictException("Position name already exists.")
        return await self.repo.update(position, data)

    async def delete_position(self, position_id: UUID) -> None:
        position = await self.get_position(position_id)
        await self.repo.soft_delete(position)
