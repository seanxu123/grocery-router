from sqlmodel import Session, select
from app.models import Price, Store, Item
from typing import List

def get_prices_for_items(session: Session, item_ids: List[int]):
    item_instances = (
        select(Price, Store)
        .join(Store)
        .where(Price.item_id.in_(item_ids))
    )
    return session.exec(item_instances).all()


def calculate_optimal_route(item_ids: List[int], price_results: list):
    basket_per_store = {} # Keeps track of all items per store: store_name -> (total_price, num_items)
    cheapest_basket = {} # Keeps track of cheapest way to get all items in basket: item_id -> (store_name, price)
    cheapest_basket_cost = 0.0

    # 1. Grouping and Individual Best Prices
    for price_obj, store_obj in price_results:
        # Track One-Stop Totals
        store_name = store_obj.name
        if store_name not in basket_per_store:
            basket_per_store[store_name] = {"total_price": 0.0, "num_items": 0}
        
        basket_per_store[store_name]["total_price"] += price_obj.price
        basket_per_store[store_name]["num_items"] += 1

        # Track Multi-Store basket (Absolute Minimum per item)
        item_id = price_obj.item_id
        if item_id not in cheapest_basket or price_obj.price < cheapest_basket[item_id]["price"]:
            cheapest_basket[item_id] = {"store_name": store_name, "price": price_obj.price}

    # 2. Final Math
    cheapest_basket_cost = sum(item["price"] for item in cheapest_basket.values())
    
    # Filter stores that actually have all requested items
    valid_stores = {store: items for store, items in basket_per_store.items() if items["num_items"] == len(item_ids)}
    
    if not valid_stores:
        cheapest_single_store = {"store": "N/A", "total_price": 0.0}
    else:
        best_store_name = min(valid_stores, key=lambda store: valid_stores[store]["total_price"])
        cheapest_single_store = {"store_name": best_store_name, "total_price": round(valid_stores[best_store_name]["total_price"], 2)}

    return {
        "one_stop": cheapest_single_store,
        "multi_stop": {
            "total_cost": round(cheapest_basket_cost, 2),
            "savings": round(cheapest_single_store["total_price"] - cheapest_basket_cost, 2),
            "breakdown": cheapest_basket
        }
    }