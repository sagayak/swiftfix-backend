from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# CORS so that React can access this API later
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Vendor data
vendor_data = {
    "photographer": "Bright Lens Photography - +91 99000 11223",
    "decoration": "Royal Decor - +91 99887 77665",
    "catering": "Taste Buds Catering - +91 98765 44332",
    "chairs": "Rent A Seat - +91 91234 56789",
    "tables": "Event Table Rentals - +91 90909 80808"
}

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {"message": "Vendor Contact Chatbot API is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    user_message = request.message.lower()

    for key, value in vendor_data.items():
        if key in user_message:
            return {"response": f"Here is the contact for {key}: {value}"}

    return {
        "response": "Sorry, I don't have the vendor info for that. Try photographer, decoration, catering, chairs or tables."
    }
