from pydantic import BaseModel, Field, computed_field


class Product(BaseModel):
    price: float
    qty: int

    @computed_field
    @property
    def total_price(self) -> float:
        return self.price * self.qty


class Booking(BaseModel):
    user_id: int
    room_id: int
    nights: int = Field(..., ge=1)
    rate_per_night: float

    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night


bookings = Booking(
    user_id=222,
    room_id=333,
    nights=3,
    rate_per_night=200.0,
)

print(bookings.total_amount)
print(bookings.model_dump())


new_product = Product(price=300, qty=2)

print(new_product.total_price)
