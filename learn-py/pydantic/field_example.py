from typing import Dict, List, Optional

from pydantic import BaseModel


class Cart(BaseModel):
    user_id: int
    items: List[str]
    qty: Dict[str, int]


class BlogPost(BaseModel):
    title: str
    content: str
    image_url: Optional[str] = None


cart_data = {
    "user_id": 112,
    "items": ["Laptop", "Mouse", "keyboard"],
    "qty": {"laptop": 2, "mouse": 2, "keyboard": 2},
}

cart_result = Cart(**cart_data)
