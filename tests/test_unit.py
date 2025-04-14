import pytest
from app import crud, models
from app.db import SessionLocal, Base, engine
from sqlalchemy.orm import Session


@pytest.fixture(scope="function")
def db_session():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def test_create_wallet_request(db_session: Session):
    wallet_data = {"trx_balance": 50.0, "bandwidth": 250.0, "energy": 125.0}
    wallet_address = "TUNITTESTADDRESS"
    request = crud.create_wallet_request(db_session, wallet_data, wallet_address)

    assert request.id is not None
    assert request.wallet_address == wallet_address
    assert request.trx_balance == 50.0
    assert request.bandwidth == 250.0
    assert request.energy == 125.0

    db_request = db_session.query(models.WalletRequest).filter(models.WalletRequest.id == request.id).first()
    assert db_request is not None
