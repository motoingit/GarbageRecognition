from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pymongo import MongoClient
import uvicorn
from datetime import datetime
import os

app = FastAPI(title="Garbage Recognition System API")

# Setup CORS for the Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Setup MongoDB
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(MONGO_URI)
db = client["garbage_recognition"]
events_collection = db["events"]

class DetectionEvent(BaseModel):
    event_type: str # 'garbage' or 'littering'
    location: dict # {'lat': float, 'lng': float}
    confidence: float
    image_url: str
    classes_detected: list[str]

@app.post("/api/events")
async def create_event(event: DetectionEvent):
    event_dict = event.model_dump()
    event_dict["timestamp"] = datetime.utcnow()
    result = events_collection.insert_one(event_dict)
    return {"status": "success", "id": str(result.inserted_id)}

@app.get("/api/events")
async def get_events(limit: int = 50):
    events = list(events_collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(limit))
    return {"events": events}

@app.get("/api/status")
async def get_status():
    return {"status": "running", "service": "Backend Processing API"}

if __name__ == "__main__":
    uvicorn.run("api_server:app", host="0.0.0.0", port=8000, reload=True)
