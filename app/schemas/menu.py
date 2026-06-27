from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class MenuCategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    sort_order: int = Field(0, ge=0)


class MenuCategoryCreate(MenuCategoryBase):
    pass


class MenuCategoryRead(MenuCategoryBase):
    model_config = ConfigDict(from_attributes=True)

    id: int


class MenuItemBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: Decimal = Field(..., gt=0, decimal_places=2)
    category_id: int
    is_available: bool = True


class MenuItemCreate(MenuItemBase):
    pass


class MenuItemUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: Decimal | None = Field(None, gt=0, decimal_places=2)
    category_id: int | None = None
    is_available: bool | None = None


class MenuItemRead(MenuItemBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
