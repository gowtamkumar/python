from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    is_active: bool


input_data = {"id": 22, "name": "gowtam kumar", "is_active": 33}

result = User(**input_data)

print(result)
