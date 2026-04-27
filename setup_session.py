"""
Session string olish uchun yordamchi skript.
Render free tier da session fayl saqlanmaydi, shuning uchun string usulini ishlating.
"""

import os
from telethon.sync import TelegramClient
from telethon.sessions import StringSession
from dotenv import load_dotenv

load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")

print("Session string olish uchun telefon raqamingizni kiriting...")

with TelegramClient(StringSession(), API_ID, API_HASH) as client:
    client.start()
    session_string = client.session.save()
    print("\n" + "="*60)
    print("SESSION STRING (buni .env ga saqlang):")
    print("="*60)
    print(session_string)
    print("="*60)
    print("\nRender Environment Variables ga SESSION_STRING nomi bilan qo'shing!")
