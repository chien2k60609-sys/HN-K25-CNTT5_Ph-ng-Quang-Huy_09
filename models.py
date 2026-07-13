from sqlalchemy import Column, Integer, String
from database import Base

class MenuItem(Base):
    __tablename__ = "customer_db"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False)
    phone_number = Column(String(20), nullable=False)
    customer_type = Column(String(20), nullable=False)