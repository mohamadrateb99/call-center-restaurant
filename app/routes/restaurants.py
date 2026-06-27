from typing import Annotated

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.dependencies import get_current_active_user
from app.schemas.restaurant import RestaurantCreate, RestaurantRead
from app.services.restaurant_service import (
    create_restaurant,
    get_restaurants,
    get_restaurant_by_id,
)

router = APIRouter(prefix="/restaurants", tags=["restaurants"])


@router.post("/", response_model=RestaurantRead)
def create_restaurant_endpoint(
    restaurant_in: RestaurantCreate,
    db: Annotated[Session, Depends(get_db)],
    user=Depends(get_current_active_user),
):
    return create_restaurant(db, restaurant_in)


@router.get("/", response_model=list[RestaurantRead])
def list_restaurants(
    db: Annotated[Session, Depends(get_db)],
    user=Depends(get_current_active_user),
):
    return get_restaurants(db)


@router.get("/{restaurant_id}", response_model=RestaurantRead)
def get_restaurant_endpoint(
    restaurant_id: int,
    db: Annotated[Session, Depends(get_db)],
    user=Depends(get_current_active_user),
):
    return get_restaurant_by_id(db, restaurant_id)