from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

mongo_uri = os.getenv("MONGO_URI") or os.getenv("MONGODB_URI") or "mongodb://localhost:27017/manuscript_db"
client = MongoClient(mongo_uri)

db_name = "manuscript_db"
# Extract database name from connection URI
uri_path = mongo_uri.replace("mongodb://", "").replace("mongodb+srv://", "")
if "/" in uri_path:
    db_part = uri_path.split("/")[-1].split("?")[0]
    if db_part:
        db_name = db_part

database = client[db_name]

def save_manuscript_content(
        manuscript_id: str,
        raw_text: str,
        chapters: list
):
    result = database.manuscript_content.insert_one({
        "manuscript_id": manuscript_id,
        "raw_text": raw_text,
        "chapters": chapters
    })

    return str(result.inserted_id)

def get_manuscript_content(content_document_id: str):
    return database.manuscript_content.find_one({
        "_id": ObjectId(content_document_id)
    })

def update_job(job_id: str, updates: dict):
    database.jobs.update_one(
        {"job_id": job_id},
        {
            "$set": {**updates, "update_at": datetime.now()}
        }
    )