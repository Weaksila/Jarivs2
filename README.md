# 🤖 Jarvis Telegram AI

Telegram akkauntingizga ulangan avto-javob bot. Google Gemini AI yordamida **insonday** gaplashadi va **har qanday** xabarga javob beradi.

## ✨ Xususiyatlar

- 💬 **Har qanday xabarga javob** — shaxsiy chatlarda avtomatik
- 🧠 **Kontekstni eslaydi** — oldingi suhbatdan xabar qiladi
- ⏱️ **Insonday tezlik** — yozish vaqtini hisobga oladi
- 😊 **Tabiiy xarakter** — samimiy, hazilomuz, emoji bilan
- 🔒 **Xavfsiz** — faqat siz to'xtatishingiz mumkin
- ☁️ **Render + UptimeRobot** — 24/7 bepul ishlash

## 🚀 Renderga joylash (Bepul 24/7)

### 1. GitHub repo yaratish
```bash
git clone https://github.com/username/jarvis-telegram-ai.git
cd jarvis-telegram-ai
# Fayllarni shu papkaga yuklang, keyin:
git add .
git commit -m "Initial commit"
git push origin main
```

### 2. Renderda Web Service yaratish
1. [render.com](https://render.com) ga kiring (GitHub orqali)
2. **New +** → **Blueprint** → GitHub reponi tanlang
3. `render.yaml` avtomatik sozlamalarni o'qiydi
4. **Environment Variables** qismiga quyidagilarni qo'lda kiriting:

| Kalit | Qiymat |
|-------|--------|
| `API_ID` | my.telegram.org dan |
| `API_HASH` | my.telegram.org dan |
| `GEMINI_API_KEY` | aistudio.google.com dan |
| `OWNER_ID` | @userinfobot dan |

5. **Deploy** tugmasini bosing

### 3. Birinchi ishga tushirish (Telefon tasdiqlash)
Render bir marta telefon raqam so'raydi:

1. Render Dashboard → **Logs** oching
2. `Please enter your phone:` ko'rinadi
3. **Shell** tabiga o'ting:
```bash
python -c "from telethon.sync import TelegramClient; TelegramClient('/tmp/session_name', API_ID, API_HASH).start()"
```
4. Telefon raqam va kodni kiriting
5. **Deploy again** qiling (session saqlanadi)

## ⏰ UptimeRobot sozlash (MUHIM!)

Render free tier 15 daqiqa faolsizlikdan keyin o'chadi. UptimeRobot har 5 daqiqada "uyg'otib" turadi.

### UptimeRobot da sozlash:
1. [uptimerobot.com](https://uptimerobot.com) ga kiring
2. **Add New Monitor** → turi: **HTTP(s)**
3. **Friendly Name:** `Jarvis Bot`
4. **URL:** `https://SIZNING-RENDER-URL.onrender.com/` 
   - (Render Dashboard dan URL ni oling)
5. **Monitoring Interval:** `5 minutes` (bepul plan maksimum)
6. **Create Monitor**

> ✅ Enda bot 24/7 ishlaydi! UptimeRobot har 5 daqiqada ping orqali serverni uyg'otib turadi.

## 🔑 Kalitlarni olish

| Kalit | Qayerdan | Nima qilish |
|-------|----------|-------------|
| `API_ID` | [my.telegram.org](https://my.telegram.org) | API development tools → app yaratish |
| `API_HASH` | [my.telegram.org](https://my.telegram.org) | App ichida |
| `GEMINI_API_KEY` | [aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey) | Create API Key |
| `OWNER_ID` | [@userinfobot](https://t.me/userinfobot) | Start bosing, ID raqamni oling |

## 🛠️ Komandalar

| Komanda | Tavsif |
|---------|--------|
| `.stop` | Botni to'xtatish (faqat owner) |

## 🌐 API Endpointlar

| URL | Tavsif |
|-----|--------|
| `/` | Asosiy sahifa (status) |
| `/health` | Health check (JSON) |
| `/ping` | Ping-pong |

## ⚠️ Muhim eslatmalar

1. **UptimeRobot** shart! Aks holda 15 daqiqadan keyin o'chadi
2. **Spam qilmang** — Telegram cheklash qo'yishi mumkin
3. **Guruhlarda** ishlatish uchun kodni o'zgartiring
4. **Session fayl** `/tmp` da saqlanadi — Render har deployda tozalanadi

## 🔄 Session String usuli (Deploydan keyin saqlanishi uchun)

Agar har deployda qayta kirishni xohlamasangiz:

```bash
# Local da bajaring:
python setup_session.py
# Chiqqan string ni Render env ga SESSION_STRING qilib qo'shing
```

## 📁 Loyiha tuzilishi

```
.
├── main.py           # Asosiy kod (Flask + Telegram)
├── requirements.txt  # Kutubxonalar
├── render.yaml       # Render sozlamalari
├── setup_session.py  # Session string olish
├── .env.example      # Muhit namunasi
├── .gitignore        # Git ignore
├── Procfile          # Heroku/Render
└── README.md         # Ushbu fayl
```

## 📝 Litsenziya

MIT — xohlagancha foydalaning.

---

**Eslatma:** Bu loyiha ta'lim maqsadida yaratilgan. Telegram qoidalarini buzmang.
