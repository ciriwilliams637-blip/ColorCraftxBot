import os
import random
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Get the token from environment variables
TOKEN = os.environ.get("BOT_TOKEN", "")

# Safety check to ensure the token is set
if not TOKEN:
    print("❌ ERROR: BOT_TOKEN environment variable not set!")
    print("Please add BOT_TOKEN in Railway Variables tab")
    exit(1)

print(f"✅ Token loaded successfully (length: {len(TOKEN)})")

# ===== Color Generation Function =====
def generate_random_color():
    """Generate a random RGB color and its hex code"""
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    hex_color = f"#{r:02x}{g:02x}{b:02x}"
    return r, g, b, hex_color

# ===== Command Handlers =====
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /start command"""
    user = update.effective_user
    welcome_msg = (
        f"🎨 *Hello {user.first_name}!*\n\n"
        "Welcome to *ColorCraftxBot* - your color generation companion!\n\n"
        "I can generate random colors for your projects. Try these commands:\n"
        "/generate - Get a random color\n"
        "/help - Show this help message"
    )
    await update.message.reply_text(welcome_msg, parse_mode='Markdown')

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /help command"""
    help_msg = (
        "🎨 *ColorCraftxBot Commands*\n\n"
        "/start - Welcome message\n"
        "/help - Show this help message\n"
        "/generate - Generate a new random color\n\n"
        "Or just send me any message and I'll generate a color for you!"
    )
    await update.message.reply_text(help_msg, parse_mode='Markdown')

async def generate_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle the /generate command to create a new color"""
    r, g, b, hex_color = generate_random_color()
    color_msg = (
        f"🎨 *Your New Color!*\n\n"
        f"*HEX:* `{hex_color}`\n"
        f"*RGB:* `({r}, {g}, {b})`"
    )
    await update.message.reply_text(color_msg, parse_mode='Markdown')

# ===== Message Handler =====
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle any text message by generating a color"""
    r, g, b, hex_color = generate_random_color()
    color_msg = (
        f"🎨 *Here's a random color!*\n\n"
        f"*HEX:* `{hex_color}`\n"
        f"*RGB:* `({r}, {g}, {b})`"
    )
    await update.message.reply_text(color_msg, parse_mode='Markdown')

# ===== Error Handler =====
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Log errors"""
    print(f"❌ Error: {context.error}")

# ===== Main Function =====
def main():
    """Start the bot"""
    print("🚀 Starting ColorCraftxBot...")

    try:
        # Build the Application
        application = Application.builder().token(TOKEN).build()
        print("✅ Application built successfully")

        # Add command handlers
        application.add_handler(CommandHandler("start", start_command))
        application.add_handler(CommandHandler("help", help_command))
        application.add_handler(CommandHandler("generate", generate_command))

        # Add a message handler for any text (but ignore commands)
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

        # Add an error handler
        application.add_error_handler(error_handler)

        # Start long polling
        print("✅ Bot is running! Waiting for messages...")
        application.run_polling(allowed_updates=Update.ALL_TYPES)

    except Exception as e:
        print(f"❌ Fatal error: {e}")
        raise

if __name__ == "__main__":
    main()
