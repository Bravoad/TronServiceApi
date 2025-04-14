from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class WalletRequestCreate(BaseModel):
    wallet_address: str = Field(..., example="TXXXXXXXXXXX")


class WalletRequestOut(BaseModel):
    id: int
    wallet_address: str
    bandwidth: Optional[float]
    energy: Optional[float]
    trx_balance: Optional[float]
    timestamp: datetime

    class Config:
        orm_mode = True


class PaginationParams(BaseModel):
    skip: int = 0
    limit: int = 10
