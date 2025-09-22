from fastapi import FastAPI, Path, HTTPException
from pydantic import BaseModel
import random
import time
import logging

app = FastAPI()
logging.basicConfig(level=logging.INFO)

# Simulated DB
mock_portfolios = [
    {"portfolioId": 1, "name": "Growth Fund", "value": 100000},
    {"portfolioId": 2, "name": "Retirement Fund", "value": 250000}
]

# Models
class Order(BaseModel):
    symbol: str
    quantity: int
    side: str  # buy/sell

class User(BaseModel):
    name: str
    email: str

@app.get("/api/v1/health")
def health_check():
    return {"status": "ok"}

@app.get("/api/v2/user/{userId}/portfolios")
def get_user_portfolios(userId: int = Path(...)):
    if random.random() < 0.5:  # 30% chance of failure
        logging.error("Failed to fetch portfolios")
        raise HTTPException(status_code=500, detail="Internal server error while fetching portfolios")

    latency = random.uniform(0.1, 1.5)
    time.sleep(latency)
    return {"userId": userId, "portfolios": mock_portfolios}

@app.post("/api/v2/user/{userId}/create")
def create_user(userId: int, user: User):
    if random.random() < 0.5:
        logging.error("User creation failed")
        raise HTTPException(status_code=500, detail="Error creating user")

    return {"status": "user created", "userId": userId, "name": user.name}

@app.get("/api/v2/market-data")
def get_market_data():
    if random.random() < 0.5:
        raise HTTPException(status_code=500, detail="Market data service is down")
    latency = random.uniform(0.2, 3.0)
    time.sleep(latency)
    return {"prices": {"AAPL": 178.2, "GOOG": 129.5, "TSLA": 254.1}}

@app.get("/api/v2/prices")
def get_prices():
    latency = random.uniform(0.1, 2.5)
    time.sleep(latency)

    if random.random() < 0.5:
        raise HTTPException(status_code=500, detail="Price feed error")

    return {"prices": [{"symbol": "ETH", "price": 1750}, {"symbol": "BTC", "price": 26300}]}

@app.post("/api/v2/orders")
def place_order(order: Order):
    if random.random() < 0.5:
        raise HTTPException(status_code=500, detail="Order execution failed")

    return {"status": "order placed", "symbol": order.symbol, "side": order.side}
