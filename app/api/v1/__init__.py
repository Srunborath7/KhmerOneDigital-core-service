from fastapi import APIRouter

from app.api.v1 import company, department, employee

router = APIRouter(prefix="/api/v1")
router.include_router(company.router)
router.include_router(department.router)
router.include_router(employee.router)

__all__ = ["router", "company", "department", "employee"]
