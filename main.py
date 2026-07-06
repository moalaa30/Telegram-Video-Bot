import yt_dlp
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ضع رمز البوت الخاص بك هنا
TOKEN = "8636148373:AAGwM-822bZYIkfBFf80qmuhY8R2UkuNtQc"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أرسل لي رابط فيديو وسأقوم بتحميله لك!")

async def handle_url(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    await update.message.reply_text("جاري تحميل الفيديو...")

    try:
        # خيارات التحميل بجودة متوسطة لتقليل الحجم
        ydl_opts = {
            'format': 'best',  # جودة 720p
            'outtmpl': 'downloads/%(title)s.%(ext)s',
            'quiet': True,  # لتقليل المخرجات
        }

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            filename = ydl.prepare_filename(info)

        # إرسال الفيديو
        with open(filename, 'rb') as video_file:
            await update.message.reply_video(video=video_file)

        # حذف الملف بعد الإرسال لتوفير المساحة
        os.remove(filename)

    except Exception as e:
        await update.message.reply_text(f"حدث خطأ أثناء التحميل: {str(e)}")

def main():
    # إنشاء التطبيق وربطه بالبوت
    app = Application.builder().token(TOKEN).build()

    # إضافة معالجات الأوامر
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_url))

    print("✅ البوت يعمل... أرسل له رابط فيديو.")
    app.run_polling()

if __name__ == "__main__":
    # تأكد من وجود مجلد downloads
    if not os.path.exists('downloads'):
        os.makedirs('downloads')
    main()