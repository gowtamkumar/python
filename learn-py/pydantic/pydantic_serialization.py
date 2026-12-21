from datetime import datetime
from typing import List

from pydantic import BaseModel, ConfigDict


class Address(BaseModel):
    street: str
    city: str
    zip_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []


model_config = ConfigDict(
    json_encoders={datetime: lambda v: v.strftime("%d-%m-%y %H:%M:%S")}
)

user = User(
    id=1,
    name="Gowtam kumar",
    email="gowtma@gmail.com",
    createdAt=datetime(2026, 3, 15, 14, 30),
    address=Address(street="Someting", city="Jashore", zip_code="7420"),
    is_active=False,
    tags=["Premium", "subscription"],
)


python_dist = user.model_dump()

print(user)
print("="*100)
print(python_dist)


json_str = user.model_dump_json()
print("="*100)
print(json_str)