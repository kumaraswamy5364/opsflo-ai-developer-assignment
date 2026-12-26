
from enum import Enum
from pydantic import BaseModel, Field


class Category(str, Enum):
    ELECTRICAL = "Electrical"
    MECHANICAL = "Mechanical"
    SENSOR = "Sensor"
    UNKNOWN = "Unknown"


class Priority(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class MaintenanceResult(BaseModel):
    complaint: str = Field(
        min_length=1,
        description="Original user complaint"
    )
    category: Category
    priority: Priority
    explanation: str = Field(
        min_length=1,
        description="Brief reason for the classification"
    )
