import ssl, os, logging
ssl._create_default_https_context = ssl._create_unverified_context
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import threading
import time

logging.basicConfig(level=logging.INFO)
BOT_TOKEN = os.getenv("8697825771:AAFTMRY6sETmvyfFfR_qEe0jsWssN93QPuM")

async def start(update: Update, context):
    await update.message.reply_text("🎬 یوتیوب بفرست! 📋 راهنما 👍")

async def youtube_handler(update: Update, context):
    text = update.message.text
    if 'youtube.com' in text or 'youtu.be' in text:
        await update.message.reply_text(
            f"🔗 `{text}`\n\n"
            f"1️⃣ @topsaverbot → 720p\n"
            f"2️⃣ Forward → @googledriveit_bot\n"
            f"✅ Upload same name!",
            parse_mode='Markdown'
        )

def run_bot():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, youtube_handler))
    app.run_polling(drop_pending_updates=True)

def keep_alive():
    while True:
        print("🤖 بات زنده...")
        time.sleep(60)

if __name__ == '__main__':
    print("🤖 بات شروع...")
    
    # بات
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()
    
    # Port 10000 (Render نیاز)
    import socket
    s = socket.socket()
    s.bind(('', 10000))
    s.listen(5)
    
    while True:
        try:
            c, addr = s.accept()
            print(f"Connected {addr}")
            c.close()
        except:
            pass