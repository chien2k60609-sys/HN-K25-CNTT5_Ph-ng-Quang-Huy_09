from pydantic import BaseModel, Field, ConfigDict
from models import CustomerModel

class CustomerRequest(BaseModel):
    id : int
    full_name : str
    email : str
    phone_number : str
    customer_type : str

    model_config = ConfigDict(from_attributes=True)

class GetAllRequest(BaseModel):
    messager: str
    data: list[CustomerRequest]
class GetCustomer(BaseModel):
    messager: str
    data: CustomerRequest
class Get
