from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class RegionBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    delivery_fee: Decimal = Field(..., ge=0, decimal_places=2)
    branch_id: int = Field(..., description="Branch that handles orders from this region")


class RegionCreate(RegionBase):
    pass


class RegionUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=100)
    delivery_fee: Decimal | None = Field(None, ge=0, decimal_places=2)
    branch_id: int | None = None


class RegionRead(RegionBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
