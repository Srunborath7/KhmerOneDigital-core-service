import enum


class AccountRole(str, enum.Enum):
    """Authorization roles matching auth-service JWT claims."""

    USER = "user"
    ADMIN = "admin"
    SUPER_ADMIN = "super_admin"


class TokenType(str, enum.Enum):
    """JWT token types."""

    ACCESS = "access"
    REFRESH = "refresh"


class EmploymentType(str, enum.Enum):
    """Employment contract types."""

    FULL_TIME = "full_time"
    PART_TIME = "part_time"
    CONTRACT = "contract"
    INTERN = "intern"


class EmployeeStatus(str, enum.Enum):
    """Lifecycle states for an employee."""

    ACTIVE = "active"
    ON_LEAVE = "on_leave"
    PROBATION = "probation"
    TERMINATED = "terminated"
    RESIGNED = "resigned"


class Gender(str, enum.Enum):
    """Employee gender options."""

    MALE = "male"
    FEMALE = "female"
    OTHER = "other"


class WarehouseType(str, enum.Enum):
    """Warehouse classification types."""

    MAIN = "main"
    BRANCH = "branch"
    TRANSIT = "transit"
    COLD_STORAGE = "cold_storage"
    VIRTUAL = "virtual"
