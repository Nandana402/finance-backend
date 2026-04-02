# schemas.py
from pydantic import BaseModel
from typing import Optional
import datetime

class UserCreate(BaseModel):
    name: str
    email: str
    role: str       # "viewer", "analyst", "admin"

class RecordCreate(BaseModel):
    amount: float
    type: str       # "income" or "expense"
    category: str
    date: Optional[datetime.date] = None
    notes: Optional[str] = None

class RecordUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str] = None
    notes: Optional[str] = None