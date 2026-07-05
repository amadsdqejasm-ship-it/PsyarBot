from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes
)

TOKEN = "PUT_YOUR_BOT_TOKEN_HERE"

# ---------- CHECK TOKEN ----------
if TOKEN == "PUT_YOUR_BOT_TOKEN_HERE" or not TOKEN:
    print("❌ TOKENی بوت بنێرە (ARAN)")
    exit()

# ---------- start ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("❓ پسیار بکە - ARAN", callback_data="ask")],
        [InlineKeyboardButton("ℹ️ ڕێنمایی - ARAN", callback_data="help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        "👋 سلاو! بوتی پسیار و وەڵام - ARAN\nدوگمەی خوارەوە هەلبژێرە:",
        reply_markup=reply_markup
    )

# ---------- button handler ----------
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "ask":
        await query.message.reply_text("✍️ تکایە پسیارەکەت بنووسە - ARAN")
        context.user_data["mode"] = "ask"

    elif query.data == "help":
        await query.message.reply_text(
            "📌 ڕێنمایی - ARAN:\n"
            "- پسیار بنووسە\n"
            "- بوت وەڵامت دەداتەوە\n"
            "- دوگمەکان بەکاربێنە"
        )

# ---------- message handler ----------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.lower()

    if context.user_data.get("mode") == "ask":
        await update.message.reply_text(f"🤖 وەڵام - ARAN:\n{text} → من وەڵامت ئەدەم")
        context.user_data["mode"] = None
        return

    if "سلاو" in text:
        await update.message.reply_text("👋 سلاو! چۆنی؟ - ARAN")
    elif "بوت" in text:
        await update.message.reply_text("🤖 من بوتی پسیارم - ARAN")
    else:
        await update.message.reply_text("❓ تێناگەم - ARAN، دوگمەی /start بەکاربێنە")

# ---------- main ----------
def main():
    print("🤖 ARAN Bot is starting...")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    app.run_polling()

if __name__ == "__main__":
    main()
