import os
import asyncio
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
from telegram.constants import ParseMode

# Load environment variables
load_dotenv()
TOKEN = os.getenv('BOT_TOKEN')

# Define the video path
VIDEO_PATH = 'invitation_videos/video.mp4'

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Send a welcome message with a video and a button."""
    # Create the button
    keyboard = [
        [InlineKeyboardButton("✅ Albatta boraman", callback_data='confirm_attendance')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Send the video with caption and button
    try:
        with open(VIDEO_PATH, 'rb') as video:
            await context.bot.send_video(
                chat_id=update.effective_chat.id,
                video=video,
                caption="Assalomu alaykum! Sizni to'yimizga taklif qilamiz!",
                reply_markup=reply_markup,
                parse_mode=ParseMode.HTML
            )
    except Exception as e:
        print(f"Error sending video: {e}")
        await update.message.reply_text(
            "Kechirasiz, video yuborishda xatolik yuz berdi. Iltimos, keyinroq urinib ko'ring.",
            parse_mode=ParseMode.HTML
        )

async def button_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle button callbacks."""
    query = update.callback_query
    await query.answer()
    
    if query.data == 'confirm_attendance':
        await query.edit_message_caption(
            caption="Rahmat! Sizning ishtirokingiz biz uchun muhim! Kuting...",
            parse_mode=ParseMode.HTML
        )

def main():
    """Start the bot."""
    # Create the Application
    application = Application.builder().token(TOKEN).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CallbackQueryHandler(button_callback))
    
    # Start the bot
    print("Bot is running...")
    application.run_polling()

if __name__ == "__main__":
    main()
