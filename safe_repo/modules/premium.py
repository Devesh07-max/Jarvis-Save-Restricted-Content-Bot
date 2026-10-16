import os
from pyrogram import filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from safe_repo import app
from config import (
    PREMIUM_CONTACT, PREMIUM_URL, PREMIUM_PLAN_1, PREMIUM_PLAN_2, PREMIUM_PLAN_3,
    PREMIUM_PLAN_4, PREMIUM_PLAN_5, PREMIUM_PLAN_6, PREMIUM_PURCHASE_TEXT,
    FREE_TRIAL_USES, PLAN_CONFIG, PAYMENT_QR_PATH
)

PLAN_ORDER = ["basic", "standard", "premium", "ultimate", "elite"]
DURATION_LABELS = {
    "weekly": "🔹 Weekly",
    "monthly": "📅 Monthly",
    "yearly": "🔥 Yearly",
}


def premium_keyboard():
    rows = []
    for key in PLAN_ORDER:
        info = PLAN_CONFIG[key]
        rows.append([InlineKeyboardButton(info["label"], callback_data=f"buyplan:{key}")])
    rows.append([InlineKeyboardButton("💬 Contact Admin", url=PREMIUM_URL)])
    return InlineKeyboardMarkup(rows)


def duration_keyboard(key):
    info = PLAN_CONFIG[key]
    rows = []
    for duration, price in info["durations"].items():
        rows.append([InlineKeyboardButton(f"{DURATION_LABELS[duration]} — {price}", callback_data=f"payplan:{key}:{duration}")])
    rows.append([InlineKeyboardButton("💬 Contact Admin", url=PREMIUM_URL)])
    rows.append([InlineKeyboardButton("⬅️ Back to Plans", callback_data="buyplans:back")])
    return InlineKeyboardMarkup(rows)


def payment_keyboard(key):
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("💬 Contact Admin", url=PREMIUM_URL)],
        [InlineKeyboardButton("⬅️ Back", callback_data=f"buyplan:{key}")],
    ])


def plan_summary(info):
    limit = "Unlimited ♾️" if info.get("daily_limit") is None else f"{info['daily_limit']} links/day"
    batch = "+ /batch" if info.get("batch") else ""
    if info.get("batch") and (
        info.get("range") or info.get("label", "").startswith("💎")
    ):
        batch = "+ /batch + range"
    footer = "+ no watermark" if info.get("no_footer") else ""
    return f"{limit} {batch} {footer}".strip()


PREMIUM_TEXT = (
    "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "⚡ **BASIC** — 10 links/day\n"
    "├ 🔹 Weekly  : ₹20 / $1\n├ 📅 Monthly : ₹90 / $1\n└ 🔥 Yearly  : ₹800 / $10 *(Save 30%!)*\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "🥈 **STANDARD** — 50 links/day + /batch\n"
    "├ 🔹 Weekly  : ₹45 / $1\n├ 📅 Monthly : ₹160 / $2\n└ 🔥 Yearly  : ₹1400 / $17 *(Save 30%!)*\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "🥇 **PREMIUM** — 100 links/day + /batch\n"
    "├ 🔹 Weekly  : ₹75 / $1\n├ 📅 Monthly : ₹260 / $3\n└ 🔥 Yearly  : ₹2250 / $27 *(Save 30%!)*\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "💎 **ULTIMATE ✨ Best Value**\n"
    "├ Links/day : Unlimited ♾️ + /batch + range\n"
    "├ 🔹 Weekly  : ₹120 / $2\n├ 📅 Monthly : ₹400 / $5\n└ 🔥 Yearly  : ₹3600 / $43 *(Save 30%!)*\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    "🔥 **ELITE**\n"
    "├ Links/day : Unlimited ♾️ + /batch + range\n"
    "├ 🚫 No watermark / no auto footer\n"
    "├ 🔹 Weekly  : ₹140 / $2\n├ 📅 Monthly : ₹480 / $5\n└ 🔥 Yearly  : ₹4000 / $43\n\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
    f"🎁 New users get **{FREE_TRIAL_USES} free uses**.\n"
    "👇 Select a plan below.\n"
)


@app.on_message(filters.command(["premium", "buypremium"]))
async def premium_info(_, message):
    await message.reply_text(PREMIUM_TEXT, reply_markup=premium_keyboard(), disable_web_page_preview=True)


@app.on_callback_query(filters.regex(r"^buyplan:(basic|standard|premium|ultimate|elite)$"))
async def choose_plan(_, query):
    key = query.data.split(":", 1)[1]
    info = PLAN_CONFIG[key]
    await query.answer()
    text = (
        f"╭━━━〔 {info['label']} 〕━━━╮\n\n"
        f"📦 **Access:** {plan_summary(info)}\n\n"
        "👇 Choose your duration:\n"
        "╰━━━━━━━━━━━━━━━━━━━━╯"
    )
    await query.message.edit_text(text, reply_markup=duration_keyboard(key))


@app.on_callback_query(filters.regex(r"^buyplans:back$"))
async def back_to_plans(_, query):
    await query.answer()
    await query.message.edit_text(PREMIUM_TEXT, reply_markup=premium_keyboard(), disable_web_page_preview=True)


@app.on_callback_query(filters.regex(r"^payplan:(basic|standard|premium|ultimate|elite):(weekly|monthly|yearly)$"))
async def payment_plan(_, query):
    _, key, duration = query.data.split(":", 2)
    info = PLAN_CONFIG[key]
    user_id = query.from_user.id
    price = info["durations"][duration]
    text = (
        f"╭━━━〔 💳 𝗣𝗔𝗬𝗠𝗘𝗡𝗧 〕━━━╮\n\n"
        f"🏷️ **Plan:** {info['label']}\n"
        f"📦 **Access:** {plan_summary(info)}\n"
        f"⏳ **Duration:** {DURATION_LABELS[duration]}\n"
        f"💰 **Price:** `{price}`\n\n"
        "1️⃣ Scan the QR below.\n"
        "2️⃣ Complete the UPI payment.\n"
        "3️⃣ Send the payment screenshot to the Admin.\n"
        f"4️⃣ Include your User ID: `{user_id}`\n\n"
        "✅ Payment verification is required before activation.\n"
        "╰━━━━━━━━━━━━━━━━━━━━╯"
    )
    await query.answer()
    if PAYMENT_QR_PATH and os.path.isfile(PAYMENT_QR_PATH):
        await app.send_photo(query.message.chat.id, PAYMENT_QR_PATH, caption=text, reply_markup=payment_keyboard(key))
    else:
        await query.message.edit_text(
            text + "\n\n⚠️ Payment QR image is missing.",
            reply_markup=payment_keyboard(key),
        )
