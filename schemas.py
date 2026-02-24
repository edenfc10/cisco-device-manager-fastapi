from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class device_create(BaseModel):
    device_name : str 
    extension : str 
    model : str 
    ip_address : str


class device_response (BaseModel):
    id : int
    status : str

class calllogcreate(BaseModel):
    id : int
    timestamp : int

class create_device(BaseModel):
    caller : str 
    calee : str 
    duration : int

class calllogresponse(calllogcreate):
    id : int
    timestamp : datetime
