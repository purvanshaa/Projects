from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


app = FastAPI()

items=[]

@app.get('/about')
def show_message():
    return {'data': 'Hello World!'}

@app.get('/items')
def get_all_items(limit:int =10) :
    return {'data': items[:limit]} 

@app.post('/items')
def create_item(item: str):
    items.append(item)
    return {'data': items}

@app.get('/items/{item_id}')
def get_items(item_id: int) -> list:
    if item_id < len(items):
        return { items[item_id]}
    else:
        raise HTTPException(status_code=404, detail="Item not found")
    

