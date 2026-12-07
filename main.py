from fastapi import FastAPI, Path, HTTPException, Query 
import json

app = FastAPI()

def load_data():
    with open("lands_for_sale.json", "r") as f:
        data = json.load(f)
        return data

@app.get('/')
def hello():
    return {"message": "A land record Management System for a real estate company"}

@app.get("/about")
def about():
    return "A Real Estate Management where we get land records of each land that is there to buy"

@app.get("/view")
def view_records():
    records = load_data()
    return records

@app.get("/records/{land_id}")
def view_record(land_id: int = Path(..., description = "This is the land ID of each Land", title = "Land ID")):
    records = load_data()

    for record in records:
        if record["id"] == land_id:
            return record
    raise HTTPException(status_code = 404 , detail = " Land Record not Found")

@app.get("/sort_records")
def sort_records(sort_by: str = Query(..., description = "Order By Total Price or Price per Sq. Foot "), order : str = Query('asc', description = "Sort in Asc or Desc order")):

    valid_fields = {
        "price_inr" : lambda item:item["price_inr"],
        "price_per_sq_ft": lambda item: item["price_per_sq_ft"],
        "area": lambda item: item["area"]["value"]
    }

    if sort_by not in valid_fields:
        raise HTTPException(status_code = 400 , detail = f"Please Select the one present in {valid_fields}")
    
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code= 400 , detail = f"Please select order as asc or desc")
    
    records = load_data()
    
    order_by = True if order == 'desc' else False
    sorted_records = sorted(records, key=valid_fields[sort_by], reverse=order_by)
    return sorted_records 