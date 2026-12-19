from pydantic import BaseModel, field_validator


class Person(BaseModel):
  first_name:str
  last_name:str
  
  @field_validator('first_name', 'last_name')
  def names_must_be_capitalize(cls, v):
    if not v.istitle():
      raise ValueError("Name must be capitilized")
    return v
  
class User(BaseModel):
  email:str # $4.44
  
  @field_validator('email')
  def normalize_email(cls, v):
    return v.lower().strip()
  

class Product(BaseModel):
  price:str 
  
  @field_validator('price', mode="before")
  def parse_price(cls, v):
    if isinstance(v, str):
      return float(v.replace('$', ""))
  