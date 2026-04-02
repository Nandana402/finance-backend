# auth.py
from fastapi import Header, HTTPException, Depends
from sqlalchemy.orm import Session
from database import get_db
import models

def get_current_user(x_user_id: int = Header(...), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == x_user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="User is inactive")
    return user

def require_admin(user=Depends(get_current_user)):
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admins only")
    return user

def require_analyst_or_above(user=Depends(get_current_user)):
    if user.role not in ["analyst", "admin"]:
        raise HTTPException(status_code=403, detail="Analysts and Admins only")
    return user