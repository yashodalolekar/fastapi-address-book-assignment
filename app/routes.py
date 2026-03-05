from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from geopy.distance import geodesic

from .database import SessionLocal
from . import crud, schemas, models

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/addresses")
def create_address(address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.create_address(db, address)


@router.get("/addresses")
def get_addresses(db: Session = Depends(get_db)):
    return crud.get_addresses(db)


@router.put("/addresses/{address_id}")
def update_address(address_id: int, address: schemas.AddressCreate, db: Session = Depends(get_db)):
    return crud.update_address(db, address_id, address)


@router.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    return crud.delete_address(db, address_id)


@router.get("/addresses/nearby")
def nearby_addresses(lat: float, lon: float, distance: float, db: Session = Depends(get_db)):
    addresses = db.query(models.Address).all()
    result = []

    for addr in addresses:
        coord1 = (lat, lon)
        coord2 = (addr.latitude, addr.longitude)

        if geodesic(coord1, coord2).km <= distance:
            result.append(addr)

    return result