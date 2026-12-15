from fastapi import APIRouter

from app.api.v1 import company, department, employee, branch, position

router = APIRouter(prefix="/api/v1")
router.include_router(company.router)
router.include_router(branch.router)
router.include_router(department.router)
router.include_router(position.router)
router.include_router(employee.router)
router.include_router(employee.employee_types_router)

__all__ = ["router", "company", "department", "employee", "position"]
