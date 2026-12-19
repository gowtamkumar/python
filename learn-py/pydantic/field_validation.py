from pydantic import BaseModel, field_validation, model_validator


class User(BaseModel):
    username: str

    @field_validation("username")
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters")
        return v


class SignupData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def password_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("password do not match")
        return values
