from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter(prefix="/users", tags=["Users"])

# No auth needed — only works if no admin exists yet
@router.post("/setup-admin")
def setup_admin(user: schemas.UserCreate, db: Session = Depends(get_db)):
    existing = db.query(models.User).filter(models.User.role == "admin").first()
    if existing:
        raise HTTPException(status_code=400, detail="Admin already exists. Use /users/ instead.")
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# Create a user (Admin only)
@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    from auth import require_admin
    if user.role not in ["viewer", "analyst", "admin"]:
        raise HTTPException(status_code=400, detail="Invalid role")
    new_user = models.User(**user.dict())
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# List all users
@router.get("/")
def list_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()

# Deactivate a user
@router.patch("/{user_id}/deactivate")
def deactivate_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = False
    db.commit()
    return {"message": "User deactivated"}