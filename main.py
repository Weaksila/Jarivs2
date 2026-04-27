import os
import asyncio
import random
import logging
import threading
from datetime import datetime
from dotenv import load_dotenv
from telethon import TelegramClient, events
from telethon.tl.types import User
import google.generativeai as genai
from flask import Flask

# Logging sozlash
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# .env fayldan sozlamalarni yuklash
load_dotenv()

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
BOT_NAME = os.getenv("BOT_NAME", "Jarvis")
OWNER_ID = int(os.getenv("OWNER_ID", "0"))
PORT = int(os.getenv("PORT", 10000))

# Flask app (UptimeRobot uchun health check)
app = Flask(__name__)

@app.route('/')
def home():
    return f"🤖 {BOT_NAME} is working! | {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

@app.route('/health')
def health():
    return {"status": "ok", "bot": BOT_NAME, "time": datetime.now().isoformat()}, 200

@app.route('/ping')
def ping():
    return "pong", 200

def run_flask():
    """Flask serverni alohida thread da ishga tushirish"""
    app.run(host='0.0.0.0', port=PORT, debug=False, use_reloader=False)

# Gemini sozlash
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Telegram client (userbot)
SESSION_PATH = os.getenv("SESSION_PATH", "/tmp/session_name")
client = TelegramClient(SESSION_PATH, API_ID, API_HASH)

# Suhbat xotirasi
chat_history = {}
MAX_HISTORY = 10

async def human_typing_delay(text_length):
    """Insonday yozish tezligi"""
    delay = min(text_length * random.uniform(0.05, 0.12), 3.0)
    await asyncio.sleep(delay)

async def get_ai_response(user_id, user_name, message_text):
    """Gemini orqali insonday javob olish"""

    system_prompt = f"""Sizning ismingiz {BOT_NAME}. Siz Telegramdagi do'stingizsiz. 
Siz insonday, samimiy, hazilomuz va tabiiy gaplashasiz. 
Qisqa javoblar bering (1-3 gap), lekin ma'noli.
Emoji ishlating, lekin ko'p emas. 
O'zbek tilida javob bering, lekin kerak bo'lsa rus/inglizcha so'zlarni ishlating.
So'roq belgisi bilan tugasa, savolga javob bering.
Agar salomlashsa, salomlang va kayfiyat so'rang.
Har doim tabiiy va do'stona bo'ling."""

    history = chat_history.get(user_id, [])
    context = "\n".join([f"{'U' if msg['is_user'] else 'A'}: {msg['text']}" for msg in history[-5:]])

    full_prompt = f"{system_prompt}\n\nOldingi suhbat:\n{context}\n\nU: {message_text}\nA:"

    try:
        response = model.generate_content(
            full_prompt,
            generation_config=genai.types.GenerationConfig(
                temperature=0.9,
                max_output_tokens=150,
            )
        )

        reply_text = response.text.strip()

        if len(reply_text) > 500:
            reply_text = reply_text[:500] + "..."

        return reply_text

    except Exception as e:
        logger.error(f"Gemini xatolik: {e}")
        return random.choice([
            "Hmm, bir narsa xato ketdi 🤔",
            "Internet sekin shekilli, keyinroq yozaman 😅",
            "Bu savolga hozir javob topa olmadim..."
        ])

def update_history(user_id, text, is_user=True):
    """Suhbat tarixini yangilash"""
    if user_id not in chat_history:
        chat_history[user_id] = []
    chat_history[user_id].append({"text": text, "is_user": is_user, "time": datetime.now()})
    if len(chat_history[user_id]) > MAX_HISTORY:
        chat_history[user_id].pop(0)

@client.on(events.NewMessage(incoming=True))
async def message_handler(event):
    """Asosiy xabar handler"""

    if not event.is_private:
        return

    if event.sender_id == OWNER_ID:
        return

    if not isinstance(event.sender, User):
        return

    user_message = event.message.message
    if not user_message:
        return

    user_id = event.sender_id
    user_name = event.sender.first_name or "Do'stim"

    logger.info(f"{user_name}: {user_message}")

    update_history(user_id, user_message, is_user=True)

    async with event.client.action(event.chat_id, 'typing'):
        ai_reply = await get_ai_response(user_id, user_name, user_message)
        await human_typing_delay(len(ai_reply))

    await event.reply(ai_reply)
    update_history(user_id, ai_reply, is_user=False)

    logger.info(f"{BOT_NAME}: {ai_reply[:50]}...")

@client.on(events.NewMessage(pattern=r'\.stop'))
async def stop_handler(event):
    """To'xtatish komandasi"""
    if event.sender_id == OWNER_ID:
        await event.reply("🛑 Jarvis to'xtatildi.")
        await client.disconnect()

async def main():
    logger.info("🤖 Jarvis ishga tushmoqda...")
    logger.info(f"🌐 Health check: http://0.0.0.0:{PORT}/")

    # Flask serverni alohida thread da ishga tushirish
    flask_thread = threading.Thread(target=run_flask, daemon=True)
    flask_thread.start()
    logger.info("✅ Flask server ishga tushdi (UptimeRobot uchun)")

    await client.start()
    logger.info("✅ Telegramga ulanildi!")

    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
