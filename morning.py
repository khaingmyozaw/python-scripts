import os
from telethon import TelegramClient
from dotenv import load_dotenv

load_dotenv()

api_id = os.getenv("TELEGRAM_API_ID")
api_hash = os.getenv("TELEGRAM_API_HASH")
target = os.getenv("TARGET_USERNAME")
message = "Hi Bae, Morning 🫶🏻"

client = TelegramClient('session', api_id, api_hash)

async def main():
    await client.send_message(target, message)

with client:
    client.loop.run_until_complete(main())