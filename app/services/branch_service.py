from uuid import UUID

from app.core.exception import NotFoundException, ConflictException
from app.domain.branch.model import Branch
from app.domain.branch.schema import BranchCreateRequest, BranchResponse, BranchUpdateRequest
from app.repositories.branch_repository import BranchRepository
from app.services.base.base_service import BaseService


class BranchService(BaseService[Branch, BranchRepository]):
    """Business logic for Branch Company management."""

    def __init__(self, repo: BranchRepository) -> None:
        super().__init__(repo, entity_name="Branch")

    async def get_branch(self, branch_id: UUID) -> Branch:
        branch = await self.repo.get_active_by_id(branch_id)
        if branch is None:
            raise NotFoundException("Branch not found.")
        return
    
    async def list_companies(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
        company_code: str | None = None,
    ) -> list[Branch]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
            company_code=company_code,
        )
    
    async def create_branch(
        self,
        payload:BranchCreateRequest,
        create_by: UUID,
        company_code: str | None = None,
    ) -> Branch:
        data = payload.model_dump()
        data["code"] = await self.repo.get_next_sequence_code()
        data["create_by"] = create_by
        data["company_code"] = company_code
        branch = Branch(**data)
        return await self.repo.create(branch)

    async def update_branch(self, branch_id: UUID, payload: BranchUpdateRequest) -> Branch:
        branch = await self.get_branch(branch_id)
        data = payload.model_dump(exclude_unset=True)

        if "name" in data and data["name"] != branch.name:
            if await self.repo.get_by_name(data["name"]) is not None:
                raise ConflictException("Branch name already exists.")
        return await self.repo.update(branch, data)

    async def delete_branch(self, branch_id: UUID) -> None:
        branch = await self.get_branch(branch_id)
        await self.repo.soft_delete(branch)