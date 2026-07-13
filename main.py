from fastapi import FastAPI
from database import Base, engine, get_db
import Session,services
from sqlchemy.orm import 

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def get_sever():
    return "API đang chạy"

@app.get("/customer")
def get_search(db :Session = Depends(get_db)):
    Customer_id = services.get_search(db=db)

    return {
        "messager": "Lấy danh sách thành công",
        "data": Customer_id
    }

@app.get("/customer/search?customer_type=")
def get_customer_search(key:str, db: Session = Depends(get_db)):
    customer_db = services.get_customer_search(key=key, db=db)
    return {
         "messager": "lấy dữu liệu thành công",
        "data": customer_db
    }
@app.get("/customer/{customer_id}")
