from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas, crud, db, tron_client

models.Base.metadata.create_all(bind=db.engine)

app = FastAPI(title="Tron Wallet Info Microservice")


def get_db():
    db_session = db.SessionLocal()
    try:
        yield db_session
    finally:
        db_session.close()


@app.post("/wallet_info", response_model=schemas.WalletRequestOut)
def get_wallet_info(payload: schemas.WalletRequestCreate, db: Session = Depends(get_db)):
    wallet_data = tron_client.get_wallet_info(payload.wallet_address)
    if wallet_data["trx_balance"] is None:
        raise HTTPException(status_code=404, detail="Адрес не найден в сети TRON")

    wallet_request = crud.create_wallet_request(db, wallet_data, payload.wallet_address)
    return wallet_request


@app.get("/wallet_requests", response_model=List[schemas.WalletRequestOut])
def read_wallet_requests(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    wallet_requests = crud.get_wallet_requests(db, skip, limit)
    return wallet_requests
