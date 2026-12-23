from fastapi import APIRouter

from app.api.v1 import (
    branch,
    company,
    department,
    employee,
    position,
    resign,
    setting,
    supplier,
    warehouse,
)

router = APIRouter(prefix="/api/v1")
router.include_router(company.router)
router.include_router(branch.router)
router.include_router(department.router)
router.include_router(position.router)
router.include_router(employee.router)
router.include_router(resign.router)
router.include_router(setting.router)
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
    "resign",
    "setting",
    "supplier",
    "warehouse",
]
