from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime

from .db import Base

class WalletRequest(Base):
    __tablename__ = "wallet_requests"

    id = Column(Integer, primary_key=True, index=True)
    wallet_address = Column(String, index=True, nullable=False)
    bandwidth = Column(Float, nullable=True)
    energy = Column(Float, nullable=True)
    trx_balance = Column(Float, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
