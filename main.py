# main.py
from fastapi import FastAPI
from database import engine
import models
from routers import users, records, dashboard

# Create all database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Finance Dashboard Backend")

# Register all routers
app.include_router(users.router)
app.include_router(records.router)
app.include_router(dashboard.router)

@app.get("/")
def root():
    return {"message": "Finance Dashboard API is running!"}