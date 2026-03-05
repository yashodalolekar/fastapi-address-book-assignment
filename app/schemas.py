from pydantic import BaseModel

class AddressCreate(BaseModel):
    name: str
    latitude: float
    longitude: float


class AddressResponse(AddressCreate):
    id: int

    class Config:
        orm_mode = True