from typing import Optional

from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class Company(BaseModel):
    name: str
    address: Optional[Address] = None


class Emplyee(BaseModel):
    name: str
    company: Optional[Company] = None

