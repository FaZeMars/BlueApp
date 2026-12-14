import math
import requests
from fastapi import FastAPI, HTTPException, Query

from project import MAX_AMOUNT, get_rate, rate_value, calculate_savings

app = FastAPI(title="BlueApp API")


@app.get("/")
def home():
    return {
        "message": "Welcome to BlueApp API",
        "documentation": "/docs",
    }

@app.get("/savings")
def savings(amount: float = Query(gt=0, le=MAX_AMOUNT)):
    try:
        card_rate = rate_value(get_rate("dolares/tarjeta"), "venta")
        mep_rate = rate_value(get_rate("dolares/bolsa"), "venta")

        card_cost = amount * card_rate
        mep_cost = amount * mep_rate

        if not math.isfinite(card_cost) or not math.isfinite(mep_cost):
            raise ValueError("Invalid calculated cost")

        savings_ars = calculate_savings(amount, card_rate, mep_rate)

    except (requests.RequestException, KeyError, TypeError, ValueError):
        raise HTTPException(
            status_code=502,
            detail="Could not obtain usable exchange rates.",
        )

    return {
        "amount_usd": amount,
        "card_cost_ars": round(card_cost, 2),
        "mep_cost_ars": round(mep_cost, 2),
        "savings_ars": savings_ars,
        "fees_included": False,
    }
