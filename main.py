
import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

AREAS = [
    "معالی آباد",
    "تاچارا",
    "کوی وحدت",
    "فرهنگ شهر"
]

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    areas = "\n".join(f"📍 {area}" for area in AREAS)

    await update.message.reply_text(
        "سلام! به فایل‌یاب املاک شیراز خوش آمدی 🏠\n\n"
        "🔎 محدوده‌های تحت پوشش:\n"
        f"{areas}\n\n"
        "فقط آگهی‌های شخصی مالک مدنظر ماست.\n"
        "سامانه در حال آماده‌سازی است."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "فایل‌یاب MelalStateBot\n"
        "بررسی آگهی‌ها در مرحله راه‌اندازی است."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN تنظیم نشده است")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("MelalStateBot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
