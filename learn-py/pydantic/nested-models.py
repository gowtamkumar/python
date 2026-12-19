from typing import List, Optional

from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    address: Address


address = Address(street="123,something", city="Jashore", postal_code="7420")

user = User(id=22, name="Gowtam kumar", address=address)

user_data = {
    "id": 2,
    "name": "Gowtam kumar",
    "address": {"street": "321 someting", "city": "Jashore", "postal_code": "7420"},
}

new_user = User(**user_data)

print(user_data)
