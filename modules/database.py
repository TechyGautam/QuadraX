import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient

# .env sits in QuadraX/, one folder above modules/
ENV_PATH = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(ENV_PATH)

MONGODB_URL = os.getenv("MONGODB_URL")
if not MONGODB_URL:
    raise RuntimeError(f"MONGODB_URL not found. Looked for .env at: {ENV_PATH}")

client = MongoClient(MONGODB_URL, serverSelectionTimeoutMS=5000)
db = client["blood_donor_db"]
donors_collection = db["donors"]