from fastapi import FastAPI, HTTPException
from typing import Optional, Query

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000},
]

app = FastAPI()


@app.get("/products")
def get_product(
    keyword: Optional[str] = Query(None, description="Lọc theo từ khóa"),
    max_price: Optional[float] = Query(None, description="Lọc theo giá"),
):
    if max_price is not None and max_price < 0:
        raise HTTPException(status_code=400, detail="max_price không đc nhỏ hơn không")
    result = products
    if keyword:
        lst = []
        for product in result:
            if keyword.lower() in product["name"].lower():
                lst.append(product)

        result = lst
    if max_price:
        lst = []
        for product in result:
            if product["price"] <= max_price:
                lst.append(product)

        result = lst

    return result
