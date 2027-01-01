import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

class DummyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ALPHA ADS Store Bot is LIVE!")

def run_dummy_server():
    port = int(os.getenv("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), DummyHandler)
    server.serve_forever()

BOT_TOKEN = os.getenv("BOT_TOKEN", "APNA_BOT_TOKEN_YAHAN_DAAL")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://lalchandsuthar890-bot.github.io/alpha-store-bot/").rstrip("/")
SUPPORT_URL = "https://t.me/ALPHA_BHAI_09"
CHANNEL_URL = "https://t.me/ALPHA_BHAI_09"

users_db = {}

def get_user(user_id: int, name: str):
    if user_id not in users_db:
        users_db[user_id] = {"name": name, "wallet": 0, "orders": 0}
    return users_db[user_id]

def main_menu_text(user, data):
    return (
        f"<b>ALPHA ADS STORE</b>\n"
        f"┃ <i>YOUR PREMIUM ADS & BOT STUDIO</i>\n\n"
        f"<b>Welcome, {user.first_name}</b>\n"
        f"<b>Telegram ID:</b> <code>{user.id}</code>\n\n"
        f"<b>Store Engine:</b> <code>ONLINE</code>\n"
        f"<b>Wallet:</b> ₹{data['wallet']}\n"
        f"<b>Orders Completed:</b> {data['orders']}\n\n"
        f"<b><i>CREATE. LAUNCH. GROW.</i></b>\n"
        f"Landing Pages • Welcome Bots\n"
        f"Meta Ads Setup • Easy renewals\n\n"
        f"<b><i>Choose a service below to get started:</i></b>"
    )

def main_menu_keyboard():
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "Open Store Panel",
                web_app=WebAppInfo(url=f"{WEBAPP_URL}/?tab=home"),
            )
        ],
        [
            InlineKeyboardButton("Landing Pages", callback_data="pages"),
            InlineKeyboardButton("Deploy Bot", callback_data="bots"),
        ],
        [
            InlineKeyboardButton("Admin Support", url=SUPPORT_URL),
            InlineKeyboardButton("Official Channel", url=CHANNEL_URL),
        ],
    ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    data = get_user(user.id, user.first_name or "User")
    await update.message.reply_text(
        main_menu_text(user, data),
        parse_mode="HTML",
        reply_markup=main_menu_keyboard(),
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user = query.from_user
    data = get_user(user.id, user.first_name or "User")

    if query.data == "back_home":
        await query.edit_message_text(
            main_menu_text(user, data),
            parse_mode="HTML",
            reply_markup=main_menu_keyboard(),
        )
        return

    if query.data == "pages":
        text = (
            "<b>Landing Pages</b>\n\n"
            "• <b>Zero Fake Click Page</b> — ₹500 / month\n"
            "  <i>Meta CAPI + Pixel + Join Request tracking</i>\n\n"
            "• <b>Normal Landing Page</b> — ₹200 / permanent\n"
            "  <i>15+ themes, DP upload & instant editing</i>"
        )
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("Open Landing Pages", web_app=WebAppInfo(url=f"{WEBAPP_URL}/?tab=pages"))],
            [InlineKeyboardButton("Order via Admin", url=SUPPORT_URL)],
            [InlineKeyboardButton("⬅ Back to Menu", callback_data="back_home")],
        ])
        await query.edit_message_text(text, parse_mode="HTML", reply_markup=kb)

    elif query.data == "bots":
        text = (
            "<b>Welcome Message Auto-DM Bot</b>\n\n"
            "• <b>Permanent Setup</b> — ₹500\n"
            "  <i>Auto-DM on join requests, media & buttons</i>\n\n"
            "• <b>Meta Ads Setup</b> — ₹1,500 / week\n"
            "  <i>Complete campaign & redirect setup</i>"
        )
        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("Open Deploy Bot", web_app=WebAppInfo(url=f"{WEBAPP_URL}/?tab=bots"))],
            [InlineKeyboardButton("Order via Admin", url=SUPPORT_URL)],
            [InlineKeyboardButton("⬅ Back to Menu", callback_data="back_home")],
        ])
        await query.edit_message_text(text, parse_mode="HTML", reply_markup=kb)

def main():
    threading.Thread(target=run_dummy_server, daemon=True).start()
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("ALPHA ADS Store Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
