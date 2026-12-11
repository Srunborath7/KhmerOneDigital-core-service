from uuid import UUID

from app.core.exception import NotFoundException
from app.domain.company.model import Company
from app.domain.company.schema import CompanyCreateRequest, CompanyUpdateRequest
from app.repositories.company_repository import CompanyRepository
from app.services.base.base_service import BaseService


class CompanyService(BaseService[Company, CompanyRepository]):
    """Business logic for Company management."""

    def __init__(self, repo: CompanyRepository) -> None:
        super().__init__(repo, entity_name="Company")

    async def get_company(self, company_id: UUID) -> Company:
        company = await self.repo.get_active_by_id(company_id)
        if company is None:
            raise NotFoundException("Company not found.")
        return company

    async def list_companies(
        self,
        skip: int = 0,
        limit: int = 100,
        is_active: bool | None = None,
    ) -> list[Company]:
        return await self.repo.list_active(
            skip=skip,
            limit=limit,
            is_active=is_active,
        )

    async def create_company(
        self,
        payload: CompanyCreateRequest,
        create_by: UUID,
    ) -> Company:
        data = payload.model_dump()
        data["code"] = await self.repo.get_next_sequence_code()
        data["create_by"] = create_by
        company = Company(**data)
        return await self.repo.create(company)

    async def update_company(self, company_id: UUID, payload: CompanyUpdateRequest) -> Company:
        company = await self.get_company(company_id)
        data = payload.model_dump(exclude_unset=True)
        return await self.repo.update(company, data)

    async def delete_company(self, company_id: UUID) -> None:
        company = await self.get_company(company_id)
        await self.repo.soft_delete(company)