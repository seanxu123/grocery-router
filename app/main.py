from fastapi import FastAPI, Depends, Query, HTTPException
from sqlmodel import Session
from typing import List

from app.database import get_session
from app.services import basket_service 

app = FastAPI(title="GroceryRouter API")

@app.get("/optimize")
def optimize_basket(
    item_ids: List[int] = Query(...), 
    session: Session = Depends(get_session)
):
    """
    Endpoint to find the cheapest way to buy a list of items.
    Compares staying at one store vs. splitting the trip.
    """
    # 1. Fetch data through service
    price_data = basket_service.get_prices_for_items(session, item_ids)
    
    if not price_data:
        raise HTTPException(status_code=404, detail="No price data found for these items.")

    result = basket_service.calculate_optimal_route(item_ids, price_data)
    return result