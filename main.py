from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def leer_raiz():
    return {"mensaje": "paiton"}

@app.get("/items/{item_id}")
def leer_item(item_id: int):
    return {"item_id": item_id, "estado": "encontrado"}
