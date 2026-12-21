from fastapi import APIRouter

from app.api.v1 import company, department, employee, branch, position, supplier, warehouse

router = APIRouter(prefix="/api/v1")
router.include_router(company.router)
router.include_router(branch.router)
router.include_router(department.router)
router.include_router(position.router)
router.include_router(employee.router)
router.include_router(supplier.type_router)
router.include_router(supplier.router)
router.include_router(warehouse.router)

__all__ = [
    "router",
    "company",
    "branch",
    "department",
    "employee",
    "position",
    "supplier",
    "warehouse",
]
