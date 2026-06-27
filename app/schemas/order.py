from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schemas.enums import OrderStatus, OrderType


class OrderItemCreate(BaseModel):
    menu_item_id: int
    quantity: int = Field(..., ge=1)
    special_instructions: str | None = Field(None, max_length=255)


class OrderItemRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    menu_item_id: int
    quantity: int
    unit_price: Decimal = Field(..., decimal_places=2)
    line_total: Decimal = Field(..., decimal_places=2)
    special_instructions: str | None = None


class OrderCreate(BaseModel):
    customer_id: int
    order_type: OrderType
    items: list[OrderItemCreate] = Field(..., min_length=1)

    # Delivery: region selects branch + fee
    region_id: int | None = None
    delivery_address: str | None = Field(None, max_length=255)

    # Pickup / Dine-In: caller selects branch directly
    branch_id: int | None = None

    notes: str | None = Field(None, max_length=500)

    @model_validator(mode="after")
    def validate_order_type_fields(self) -> "OrderCreate":
        if self.order_type == OrderType.DELIVERY:
            if self.region_id is None:
                raise ValueError("region_id is required for delivery orders")
            if not self.delivery_address:
                raise ValueError("delivery_address is required for delivery orders")
            if self.branch_id is not None:
                raise ValueError("branch_id must not be set for delivery orders")
        else:
            if self.branch_id is None:
                raise ValueError("branch_id is required for pickup and dine-in orders")
            if self.region_id is not None or self.delivery_address:
                raise ValueError("region_id and delivery_address apply only to delivery orders")
        return self


class OrderRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    branch_id: int
    order_type: OrderType
    status: OrderStatus

    region_id: int | None = None
    delivery_address: str | None = None
    delivery_fee: Decimal = Field(default=Decimal("0.00"), decimal_places=2)

    subtotal: Decimal = Field(..., decimal_places=2)
    total: Decimal = Field(..., decimal_places=2)

    notes: str | None = None
    items: list[OrderItemRead]
    created_at: datetime
    updated_at: datetime
