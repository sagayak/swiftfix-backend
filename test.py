from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SwiftFix AI MVP")

# Data models
class Complaint(BaseModel):
    resident_name: str
    flat_number: str
    phone: str
    title: str
    description: str

# In-memory store for now
complaints_db = []
next_id = 1

@app.post("/complaint")
def create_complaint(item: Complaint):
    global next_id
    complaint = {
        "id": next_id,
        "resident_name": item.resident_name,
        "flat_number": item.flat_number,
        "phone": item.phone,
        "title": item.title,
        "description": item.description,
        "status": "Submitted"
    }
    complaints_db.append(complaint)
    next_id += 1
    return complaint

@app.get("/complaints")
def list_complaints():
    return complaints_db
