from motor.motor_asyncio import AsyncIOMotorClient
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

# MongoDB connection string
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "battery_smart")

# Async client for FastAPI
async_client = AsyncIOMotorClient(MONGODB_URL)
async_db = async_client[DATABASE_NAME]

# Sync client for LangChain tools (they work synchronously)
sync_client = MongoClient(MONGODB_URL)
sync_db = sync_client[DATABASE_NAME]

# Collections
stations_collection = sync_db["stations"]
users_collection = sync_db["users"]
swaps_collection = sync_db["swap_history"]
subscriptions_collection = sync_db["subscriptions"]
leave_collection = sync_db["leave_requests"]
conversations_collection = sync_db["conversations"]

# Async collections for FastAPI routes
async_stations = async_db["stations"]
async_users = async_db["users"]
async_swaps = async_db["swap_history"]