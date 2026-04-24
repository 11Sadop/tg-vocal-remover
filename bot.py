import os
import asyncio
import logging
import shutil
from pathlib import Path
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from audio_separator.separator import Separator

# Setup logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

# Config
BOT_TOKEN = os.environ.get("BOT_TOKEN", "8355807969:AAGPS7FUtKBsWZx_iHdC6QrFj2CIQGalZCg")
TEMP_DIR = Path("temp")
TEMP_DIR.mkdir(exist_ok=True)

# Initialize Separator with the best model for vocals
# UVR-MDX-NET-Voc_FT is highly recommended for clean vocal extraction
MODEL_NAME = "UVR-MDX-NET-Voc_FT"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 أهلاً بك في بوت عزل الصوت الاحترافي!\n\n"
        "أرسل لي مقطع صوتي أو فيديو وسأقوم بفصل صوت المغني عن الموسيقى بجودة عالية جداً باستخدام الذكاء الاصطناعي 🎤🎸",
        reply_markup=ReplyKeyboardMarkup([['/start']], resize_keyboard=True)
    )

async def handle_media(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    file = None
    
    if message.audio:
        file = message.audio
    elif message.voice:
        file = message.voice
    elif message.video:
        file = message.video
    elif message.document and message.document.mime_type.startswith(('audio/', 'video/')):
        file = message.document
    
    if not file:
        await message.reply_text("الرجاء إرسال ملف صوتي أو فيديو صالح ⚠️")
        return

    # User feedback
    status_msg = await message.reply_text("📥 جاري تحميل الملف... يرجى الانتظار")
    
    # Create unique folder for this request
    chat_id = update.effective_chat.id
    work_dir = TEMP_DIR / str(chat_id)
    if work_dir.exists():
        shutil.rmtree(work_dir)
    work_dir.mkdir(parents=True)
    
    try:
        # Download file
        tg_file = await context.bot.get_file(file.file_id)
        input_path = work_dir / f"input_{file.file_id[:8]}"
        await tg_file.download_to_drive(input_path)
        
        await status_msg.edit_text("🧠 جاري معالجة الصوت باستخدام الذكاء الاصطناعي... \nقد تستغرق هذه العملية دقيقة أو أكثر حسب طول المقطع.")
        
        # Initialize separator
        separator = Separator()
        # Load the model
        separator.load_model(MODEL_NAME)
        
        # Perform separation
        # This will output files into the same directory
        output_files = separator.separate(str(input_path))
        
        await status_msg.edit_text("📤 اكتملت المعالجة! جاري إرسال النتائج...")
        
        # Identify output files
        # UVR-MDX-NET-Voc_FT usually outputs (Instrumental) and (Vocals)
        for out_file in output_files:
            file_path = Path(work_dir) / out_file
            label = "🎤 صوت المغني (Vocals)" if "Vocals" in out_file else "🎸 الموسيقى (Instrumental)"
            await context.bot.send_audio(
                chat_id=chat_id,
                audio=open(file_path, 'rb'),
                caption=label,
                title=label
            )
            
        await status_msg.delete()
        
    except Exception as e:
        logger.error(f"Error during processing: {e}")
        await status_msg.edit_text(f"❌ حدث خطأ أثناء المعالجة: {str(e)[:100]}")
    finally:
        # Cleanup
        if work_dir.exists():
            shutil.rmtree(work_dir)

def main():
    # Force use of CPU if no GPU is found (Render limitation)
    os.environ["ONNXRUNTIME_PROVIDER"] = "CPUExecutionProvider"
    
    application = Application.builder().token(BOT_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.AUDIO | filters.VOICE | filters.VIDEO | filters.Document.ALL, handle_media))
    
    logger.info("Bot started...")
    application.run_polling()

if __name__ == '__main__':
    main()
