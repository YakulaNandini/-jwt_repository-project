from typing import Optional

from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def read_root():
    return {"Message": "Query parameters example"}
products = [
    {"id": 1, "name": "Laptop", "category": "Electronics", "price": 1000},
    {"id": 2, "name": "Mouse", "category": "Electronics", "price": 50},
    {"id": 3, "name": "Keyboard", "category": "Electronics", "price": 80},
    {"id": 4, "name": "Monitor", "category": "Electronics", "price": 200},
    {"id": 5, "name": "Chair", "category": "Furniture", "price": 150},
]
@app.get("/products")
def search_products(category: Optional[str] = None, min_price: Optional[float] = None, max_price: Optional[float] = None):
    filtered_products = products

    if category:
        filtered_products = [product for product in filtered_products if product["category"].lower() == category.lower()]

    if min_price is not None:
        filtered_products = [product for product in filtered_products if product["price"] >= min_price]

    if max_price is not None:
        filtered_products = [product for product in filtered_products if product["price"] <= max_price]

    return filtered_products