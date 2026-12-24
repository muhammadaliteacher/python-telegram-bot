from pymongo import AsyncMongoClient
from config import MONGO_URL

client = AsyncMongoClient(MONGO_URL)
db = client["murojaat_bot"]

users = db["users"]        # ro'yxatdan o'tgan foydalanuvchilar
messages = db["messages"]  # admindagi xabar -> qaysi userdan kelgani

async def get_user(user_id):
    return await users.find_one({"_id": user_id})

async def add_user(user_id, name, phone, username):
    await users.insert_one({
        "_id": user_id,
        "name": name,
        "phone": phone,
        "username": username,
    })

async def get_all_users():
    return await users.find().to_list()


async def save_message(admin_msg_id, user_id):
    await messages.insert_one({"_id": admin_msg_id, "user_id": user_id})


async def get_message_owner(admin_msg_id):
    msg = await messages.find_one({"_id": admin_msg_id})
    if msg:
        return msg["user_id"]
    return None
