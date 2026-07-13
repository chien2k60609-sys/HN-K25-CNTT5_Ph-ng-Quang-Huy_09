from sqlchemy.orm import Session
from models import CustomerModel
import schemas

def get_all_db(db:Session):
    return db.query(CustomerModel).all()

def get_customer_id()