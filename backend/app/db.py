from pymongo import MongoClient
import os

MONGO_URI = os.environ.get(
    "MONGO_URI",
    "mongodb+srv://pranavpayghan:pranavpayghan123@pranav1.lablrrj.mongodb.net/?appName=Pranav1"
)

client = MongoClient(MONGO_URI)
db = client["ip_monitoring_system"]

users_collection = db["users"]
ip_logs_collection = db["ip_logs"]
blacklist_collection = db["blacklist"]
config_collection = db["config"]