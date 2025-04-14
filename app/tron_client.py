from tronpy import Tron
from tronpy.exceptions import AddressNotFound


def get_wallet_info(wallet_address: str) -> dict:
    client = Tron()
    try:
        trx_balance = client.get_account_balance(wallet_address)
        resources = client.get_account_resource(wallet_address)
        bandwidth = resources.get("freeNetUsed", 0.0)
        energy = resources.get("EnergyUsed", 0.0)

        return {
            "trx_balance": trx_balance,
            "bandwidth": float(bandwidth),
            "energy": float(energy)
        }
    except AddressNotFound:
        return {
            "trx_balance": None,
            "bandwidth": None,
            "energy": None
        }
