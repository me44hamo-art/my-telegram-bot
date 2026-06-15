import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

BOT_TOKEN = os.environ.get("8986406520:AAGdWcQi-4RrWh33neinMsp-pvR1MdG3eZs")

AUTO_REPLY_MESSAGE = (
    "السلام عليكم\n"
    "أنا المساعد الآلي الخاص بـ المبرمج REKA\n"
    "هوا غير متاح حاليا\n"
    "تفضل بطلبك وسوف يتم الرد عليك في اقرب وقت ممكن\n" 
    "شكرا لك 🌠"
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if update.message and update.message.chat.type == "private":
        await update.message.reply_text(AUTO_REPLY_MESSAGE)


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT & filters.ChatType.PRIVATE, auto_reply))

    print("✅ البوت شغال... اضغط Ctrl+C للإيقاف")
    app.run_polling()


if __name__ == "__main__":
    main()