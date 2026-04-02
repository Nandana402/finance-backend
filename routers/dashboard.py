from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from auth import require_analyst_or_above
import models
from collections import defaultdict

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/summary")
def get_summary(db: Session = Depends(get_db), user=Depends(require_analyst_or_above)):
    records = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.is_deleted == False
    ).all()

    total_income = sum(r.amount for r in records if r.type == "income")
    total_expense = sum(r.amount for r in records if r.type == "expense")
    net_balance = total_income - total_expense

    # Category wise totals
    category_totals = defaultdict(float)
    for r in records:
        category_totals[r.category] += r.amount

    # Recent 5 records
    recent = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.is_deleted == False
    ).order_by(models.FinancialRecord.date.desc()).limit(5).all()

    # Monthly trends
    monthly = defaultdict(lambda: {"income": 0.0, "expense": 0.0})
    for r in records:
        key = f"{r.date.year}-{str(r.date.month).zfill(2)}"
        monthly[key][r.type] += r.amount

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "net_balance": net_balance,
        "category_totals": dict(category_totals),
        "recent_activity": recent,
        "monthly_trends": dict(sorted(monthly.items()))
    }