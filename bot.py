from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CallbackQueryHandler, MessageHandler, CommandHandler, ContextTypes, filters
import subprocess
import os


boardButton("تحميل من تيك توك", callba
# حط هنا التوكن اللي عطاهولك BotFather
BOT_TOKEN = "8525350499:AAFz2DQ1AmHyPBW0sq1DB8Kw3VZud8MYc7U"

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKe
yck_data='tiktok')],
        [InlineKeyboardButton("تحميل من إنستغرام", callback_data='instagram')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("هلا بيك في بوت VJ 😎\nاختر منين تحب تحمل الفيديو:", reply_markup=reply_markup)

# التعامل مع الضغط على الزر
async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data['platform'] = query.data
    await query.edit_message_text(text=f"تمام! ابعث لي رابط الفيديو من {query.data} الآن")

# التعامل مع ارسال الرابط
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    platform = context.user_data.get('platform', None)
    if platform:
        await update.message.reply_text("جاري تحميل الفيديو... ⏳")
        # تحميل الفيديو باستخدام yt-dlp
        filename = "video.mp4"
        subprocess.run(["yt-dlp", "-f", "mp4", url, "-o", filename])
        # ارسال الفيديو للمستخدم
        await update.message.reply_video(video=open(filename, "rb"))
        os.remove(filename)
        await update.message.reply_text("تم التحميل! 🎉\nاختار خدمة ثانية او ابعث رابط آخر")
    else:
        await update.message.reply_text("اضغط على زر الخدمة أولاً 😎")

# التطبيق الرئيسي
app = ApplicationBuilder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

print("بوت VJ شغال 😎")
app.run_polling()
