from telegram import Update
from telegram.ext import Application, MessageHandler, ContextTypes, filters

TOKEN = 8818163237:AAHSfV4tilUnf-eJbEp-BGL4erc0fH4S6Lc

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        if update.message.text.strip() == "السلام عليكم":
            await update.message.reply_text("وعليكم السلام ورحمة الله وبركاته")

app = Application.builder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
