from typing import Optional

from pydantic import BaseModel, Field


class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples=["Gowtam kumar"],
    )
    department: Optional[str] = "General"
    salary: float = Field(..., ge=10000, le=100000, description="Annual Salary in USD")


class user(BaseModel):
    email: str = Field(
        ...,
        regex=r"",
    )
    phone: str = Field(
        ...,
        regex=r"",
    )
    age: int = Field(..., ge=0, le=100, description="Age in years")
    discount: float = Field(..., ge=0, le=100, description="discount Pertange")
