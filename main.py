from telethon.sync import TelegramClient
from datetime import datetime, timedelta, timezone
from dotenv import load_dotenv
import os
import asyncio
import re

# Load .env variables
load_dotenv()
api_id = int(os.getenv('API_ID'))
api_hash = os.getenv('API_HASH')

# Chat and target setup
chat_username = '@balashovgennady510'
target_number_pattern = re.compile(r'89365076087')

# Use UTC-aware datetime
month_ago = datetime.now(timezone.utc) - timedelta(days=30)

async def main():
    count = 0
    async with TelegramClient('anon', api_id, api_hash) as client:
        print(f"📆 Scanning messages from: {month_ago.isoformat()}...\n")

        async for message in client.iter_messages(chat_username, offset_date=month_ago, reverse=True):
            if message.message and target_number_pattern.search(message.message):
                print(f"[{message.date}] Match: {message.message[:80].strip()}")
                count += 1

        print(f"\n✅ Total messages containing 89365076087 in last 30 days: {count}")

asyncio.run(main())
