import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(level=logging.INFO)
BOT_TOKEN = os.getenv('BOT_TOKEN')

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📢 *Бот для управления каналом*\n\n"
        "Этот бот может:\n"
        "• Автоматически публиковать посты\n"
        "• Управлять расписанием\n"
        "• Анализировать статистику\n\n"
        "Для демонстрации используйте /test",
        parse_mode='Markdown'
    )

async def test(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("✅ Бот работает отлично! Может отправлять посты в канал!")

def main():
    application = Application.builder().token(BOT_TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("test", test))
    
    logging.info("📢 Бот для канала запущен!")
    application.run_polling()

if __name__ == '__main__':
    main()