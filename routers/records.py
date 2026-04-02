from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from auth import get_current_user, require_admin
from datetime import date as DateType
import models, schemas

router = APIRouter(prefix="/records", tags=["Records"])

# View all records — with filters + pagination
@router.get("/")
def get_records(
    type: str = None,
    category: str = None,
    from_date: DateType = None,
    to_date: DateType = None,
    page: int = 1,
    page_size: int = 10,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    query = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.is_deleted == False
    )
    if type:
        query = query.filter(models.FinancialRecord.type == type)
    if category:
        query = query.filter(models.FinancialRecord.category == category)
    if from_date:
        query = query.filter(models.FinancialRecord.date >= from_date)
    if to_date:
        query = query.filter(models.FinancialRecord.date <= to_date)

    total = query.count()
    records = query.offset((page - 1) * page_size).limit(page_size).all()

    return {
        "page": page,
        "page_size": page_size,
        "total": total,
        "records": records
    }

# Create a record (Admin only)
@router.post("/")
def create_record(
    record: schemas.RecordCreate,
    db: Session = Depends(get_db),
    admin=Depends(require_admin)
):
    new_record = models.FinancialRecord(**record.dict(), created_by=admin.id)
    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record

# Update a record (Admin only)
@router.put("/{record_id}")
def update_record(
    record_id: int,
    data: schemas.RecordUpdate,
    db: Session = Depends(get_db),
    admin=Depends(require_admin)
):
    record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id,
        models.FinancialRecord.is_deleted == False
    ).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    for key, value in data.dict(exclude_unset=True).items():
        setattr(record, key, value)
    db.commit()
    return record

# Soft Delete (Admin only) — marks as deleted, doesn't remove from DB
@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    admin=Depends(require_admin)
):
    record = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.id == record_id,
        models.FinancialRecord.is_deleted == False
    ).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    record.is_deleted = True  # ✅ Soft delete — data stays in DB
    db.commit()
    return {"message": "Record soft deleted successfully"}