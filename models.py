from sqlalchemy import Column, Integer, String, Float, Date, Boolean
from database import Base
import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True)
    role = Column(String)
    is_active = Column(Boolean, default=True)


class FinancialRecord(Base):
    __tablename__ = "records"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    type = Column(String)
    category = Column(String)
    date = Column(Date, default=datetime.date.today)
    notes = Column(String, nullable=True)
    created_by = Column(Integer)
    is_deleted = Column(Boolean, default=False)  # ✅ Soft delete field