from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from . import database_models
from .models import Product
from .database import session,engine

app = FastAPI()
database_models.Base.metadata.create_all(bind=engine)
@app.get("/")
def root():
    return {"Welcome to the webpage"}

@app.get("/about")
def about():
    return "This is about page bro"

# products = [
#     Product(id=1,name="phone",description="budget phone",price=99,quantity=11),
#     Product(id=2, name="laptop  ", description="Acer", price=999, quantity=11),
#     Product(id=3, name="microphone", description="budget phone miccrophone", price=99, quantity=11),
#     Product(id=4, name="phone", description="budget phone", price=99, quantity=11),
#
# ]
#
# def init_db():
#     db=session()
#     count = db.query(database_models.Product).count
#     if count ==0 :
#         for product in products:
#             db.add(database_models.Product(**product.model_dump()))
#         db.commit()
#
# init_db()

def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{product_id}")
def get_product_by_id(product_id:int,db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id == product_id).first()

    if db_product:
        return db_product
    else:
        return "Product not found"

@app.post("/product")
def add_product(product: Product,db:Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return product