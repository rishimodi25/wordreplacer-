import asyncio
from telethon import TelegramClient
from telethon.sessions import StringSession
import os

# =============================
# CONFIG
# =============================
api_id = int(os.getenv("API_ID"))
api_hash = os.getenv("API_HASH")
string_session = os.getenv("STRING_SESSION")

source_channel = "@your_channel_username_or_id"  # Must be your channel/admin
# Word replacements
REPLACE_MAP = {
    "@Slayber007": "@vishnuisbck",
}

# =============================
# FUNCTIONS
# =============================
def replace_words(text):
    if not text:
        return text
    for old, new in REPLACE_MAP.items():
        text = text.replace(old, new)
    return text

# =============================
# MAIN
# =============================
async def main():
    async with TelegramClient(StringSession(string_session), api_id, api_hash) as client:
        print("✅ Connected")

        # Get the channel entity
        channel = await client.get_entity(source_channel)

        print("🔁 Editing last 100 messages...")

        async for message in client.iter_messages(channel, limit=100):
            try:
                if message.text:
                    new_text = replace_words(message.text)
                    if new_text != message.text:
                        await message.edit(new_text)
                        print(f"Edited message ID {message.id}")
                # Optional: skip media messages or add caption editing
            except Exception as e:
                print(f"Failed to edit message {message.id}: {e}")

        print("✅ Done editing messages!")

# Run the bot
asyncio.run(main())
