import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from src.analyzer import summarize

logging.basicConfig(level=logging.INFO)
logging.getLogger("httpx").setLevel(logging.WARNING)

# Store recent outcomes in memory for this starter version.
history = []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "DTR Intelligence Core is online.\n"
        "Commands:\n"
        "/add D - record Dragon\n"
        "/add T - record Tiger\n"
        "/add X - record Tie\n"
        "/stats - view observed statistics\n"
        "/history - view recent results\n"
        "/clear - clear the current session"
    )

async def add_result(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Usage: /add D, /add T, or /add X")
        return
    result = context.args[0].upper()
    if result not in {"D", "T", "X"}:
        await update.message.reply_text("Use D (Dragon), T (Tiger), or X (Tie).")
        return
    history.append(result)
    await update.message.reply_text(
        f"Recorded: {result}\nTotal recorded: {len(history)}"
    )

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(summarize(history))

async def show_history(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not history:
        await update.message.reply_text("No results recorded yet.")
        return
    await update.message.reply_text("Latest results: " + " ".join(history[-30:]))

async def clear(update: Update, context: ContextTypes.DEFAULT_TYPE):
    history.clear()
    await update.message.reply_text("Session history cleared.")

def main():
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN in Railway Variables.")
    app = Application.builder().token(token).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("add", add_result))
    app.add_handler(CommandHandler("stats", stats))
    app.add_handler(CommandHandler("history", show_history))
    app.add_handler(CommandHandler("clear", clear))
    app.run_polling()

if __name__ == "__main__":
    main()
