from pydantic import BaseModel, Field, field_validator  # noqa: I001
from typing import Optional


class ProductSchema(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    price: float = Field(..., gt=0)
    in_stock: bool = True

    @field_validator('name')
    @classmethod
    def name_must_be_alphanumeric(cls, v: str) -> str:
        if v.isdigit():
            raise ValueError('Название продукта должно быть буквенно-цифровым')
        return v


class ProductCreate(ProductSchema):
    pass


class ProductResponse(ProductSchema):
    id: int


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str
    is_active: bool

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str


class UserResponse(BaseModel):  # noqa: F811
    id: int
    username: str
    is_active: bool

    class Config:
        from_attributes = True


class ProductResponseWithOwner(BaseModel):
    id: int
    name: str
    price: float
    owner: Optional[UserResponse] = None  # Владелец продукта  # noqa: UP045

    class Config:
        from_attributes = True
