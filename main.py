from fastapi import FastAPI, Request

app = FastAPI()

def create_shipment_packages(shipment):
    items = shipment.get('items', [])

    total_volume = 0.0
    for item in items:
        product = item.get('product', {})
        length = product.get('length') or 0.0
        width = product.get('width') or 0.0
        height = product.get('height') or 0.0
        quantity = item.get('quantity') or 0.0

        total_volume += length * width * height * quantity

    if 0 <= total_volume < 200:
        box_id = 25
    elif 200 <= total_volume < 1000:
        box_id = 26
    else:
        return {"packages": []}

    return {
        "packages": [
            {
                "box_type": box_id,
                "items": [
                    {"id": i.get("id"), "quantity": i.get("quantity")}
                    for i in items
                ]
            }
        ]
    }

@app.post("/cartonization")
async def cartonization(request: Request):
    shipment = await request.json()
    return create_shipment_packages(shipment)
