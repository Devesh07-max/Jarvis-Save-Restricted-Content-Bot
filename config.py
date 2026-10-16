# safe_repo configuration
from os import getenv
import os

def _int_env(name, default=0):
    value = getenv(name, str(default)).strip()
    return int(value) if value else default

API_ID = _int_env("API_ID", 0)
API_HASH = getenv("API_HASH", "").strip()
BOT_TOKEN = getenv("BOT_TOKEN", "").strip()

def _csv_int_env(name, default=""):
    raw = getenv(name, default).strip()
    if not raw:
        return []
    values = []
    for item in raw.split(","):
        item = item.strip()
        if item:
            try:
                values.append(int(item))
            except ValueError:
                raise ValueError(f"{name} must contain comma-separated integer IDs")
    return values

OWNER_ID = _csv_int_env("OWNER_ID", "")
MONGO_DB = getenv("MONGO_DB", "").strip()
LOG_GROUP = _int_env("LOG_GROUP", 0)

# Force-subscribe channels. CHANNEL_ID is intentionally updated to the new
# primary channel requested for deployment.
CHANNEL_ID = _int_env("CHANNEL_ID", -1004427245780)
CHANNEL_ID_2 = _int_env("CHANNEL_ID_2", -1004421326321)
CHANNEL_IDS = [x for x in (CHANNEL_ID, CHANNEL_ID_2) if x]

PREMIUM_CONTACT = "@PremiumPurchaseRobot"
PREMIUM_URL = "https://t.me/PremiumPurchaseRobot"
SUPPORT_URL = "https://t.me/PremiumPurchaseRobot"

PREMIUM_PLAN_1 = "10 links/day"
PREMIUM_PLAN_2 = "50 links/day + /batch"
PREMIUM_PLAN_3 = "100 links/day + /batch"
PREMIUM_PLAN_4 = "Unlimited ♾️ + /batch + range"
PREMIUM_PLAN_5 = ""
PREMIUM_PLAN_6 = ""

PREMIUM_PURCHASE_TEXT = """💎 Premium Purchase

1. Jo Premium Plan aapko pasand ho, uska payment Admin ke official QR par karein. 💳
Payment complete hone ke baad:

2. 🤖 Save Restricted Bot me /id command karke apni Telegram User ID nikalein.
3. 📸 Payment ka screenshot lein.
4. 🆔 Payment screenshot ke saath apni User ID Admin ko send karein.
5. ✅ Payment verify hone ke baad aapka Premium Plan 5 minutes ke andar activate kar diya jayega.
"""

FREE_TRIAL_USES = 10
BATCH_SIZE = 400
BATCH_DELAY = 1.5
UPLOAD_TOTAL_TIMEOUT = _int_env("UPLOAD_TOTAL_TIMEOUT", 1000)
POST_UPLOAD_TIMEOUT = max(15, _int_env("POST_UPLOAD_TIMEOUT", 60))
FORWARD_TIMEOUT = max(15, _int_env("FORWARD_TIMEOUT", 90))
TRANSFER_IDLE_TIMEOUT = max(60, _int_env("TRANSFER_IDLE_TIMEOUT", 120))
TRANSFER_RETRIES = max(1, _int_env("TRANSFER_RETRIES", 3))
# Maximum time allowed for one batch item before it is skipped and the batch continues.
FILE_TASK_TIMEOUT = max(120, _int_env("FILE_TASK_TIMEOUT", 1800))
# Public-media downloader bounds.  yt-dlp and ffmpeg remain isolated from the
# existing Telegram batch pipeline.
MEDIA_INPUT_TIMEOUT = max(30, _int_env("MEDIA_INPUT_TIMEOUT", 120))
MEDIA_DOWNLOAD_TIMEOUT = max(60, _int_env("MEDIA_DOWNLOAD_TIMEOUT", 1800))


# Subscription plan configuration. Prices can be changed here without touching the code.
PLAN_CONFIG = {
    "basic": {
        "label": "⚡ Basic",
        "daily_limit": 10,
        "batch": False,
        "batch_limit": 0,
        "durations": {
            "weekly": "₹20 / $1",
            "monthly": "₹90 / $1",
            "yearly": "₹800 / $10 (Save 30%!)",
        },
    },
    "standard": {
        "label": "🥈 Standard",
        "daily_limit": 50,
        "batch": True,
        "batch_limit": 50,
        "durations": {
            "weekly": "₹45 / $1",
            "monthly": "₹160 / $2",
            "yearly": "₹1400 / $17 (Save 30%!)",
        },
    },
    "premium": {
        "label": "🥇 Premium",
        "daily_limit": 100,
        "batch": True,
        "batch_limit": 100,
        "durations": {
            "weekly": "₹75 / $1",
            "monthly": "₹260 / $3",
            "yearly": "₹2250 / $27 (Save 30%!)",
        },
    },
    "ultimate": {
        "label": "💎 Ultimate ✨ Best Value",
        "daily_limit": None,
        "batch": True,
        "batch_limit": BATCH_SIZE,
        "durations": {
            "weekly": "₹120 / $2",
            "monthly": "₹400 / $5",
            "yearly": "₹3600 / $43 (Save 30%!)",
        },
    },
    "elite": {
        "label": "🔥 Elite",
        "daily_limit": None,
        "batch": True,
        "batch_limit": BATCH_SIZE,
        "no_footer": True,
        "range": True,
        "durations": {
            "weekly": "₹140 / $2",
            "monthly": "₹480 / $5",
            "yearly": "₹4000 / $43",
        },
    },
}

DEFAULT_PLAN = "basic"
PAYMENT_QR_PATH = getenv("PAYMENT_QR_PATH", "payment_qr.jpg")
MEDIA_FOOTER = "@Restricted_Content_SaveBot ⚡"
