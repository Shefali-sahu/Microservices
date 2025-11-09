from pydantic import BaseModel

class OrderCreate(BaseModel):
    user_id: int
    item_name: str
    amount: float

class OrderResponse(BaseModel):
    id: int
    user_id: int
    item_name: str
    amount: float

    class Config:
        from_attributes = True
