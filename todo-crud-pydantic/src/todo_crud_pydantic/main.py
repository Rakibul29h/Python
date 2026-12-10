from fastapi import FastAPI
from .models import Product

app = FastAPI()

@app.get("/")
def root():
    return {"Welcome to the webpage"}

@app.get("/about")
def about():
    return "This is about page bro"

products = [
    Product(id=1,name="phone",description="budget phone",price=99,quantity=11),
    Product(id=2, name="laptop  ", description="Acer", price=999, quantity=11),
    Product(id=3, name="microphone", description="budget phone miccrophone", price=99, quantity=11),
    Product(id=4, name="phone", description="budget phone", price=99, quantity=11),

]

@app.get("/products")
def get_all_products():
    return products