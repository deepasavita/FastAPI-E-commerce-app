# import motor.motor_asyncio
# from config import config


# client = motor.motor_asyncio.AsyncIOMotorClient(config.get("MONGO_URI"))
# db = client[config["DB_NAME"]]


import motor.motor_asyncio

# Directly set MongoDB URI and DB name for Codespaces
MONGO_URI = "mongodb://localhost:27017"
DB_NAME = "ecommerce_db"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URI)
db = client[DB_NAME]
