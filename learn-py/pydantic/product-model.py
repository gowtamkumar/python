from pydantic import BaseModel


class Product(BaseModel):
      id:int
      name:str
      price:float
      in_stock:bool = True
      

product_one = Product(id=11, name="HP laptop", price=999.99, in_stock=True)
product_two = Product(id=33, name="hp used laptop", price=555.55, in_stock=False)

product_three = Product(name="keyboard")