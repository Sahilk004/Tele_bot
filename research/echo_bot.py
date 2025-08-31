import os
import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

# Configure logging
logging.basicConfig(level=logging.INFO)

# Initialize bot and dispatcher
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

# Command handler (/start and /help)
@dp.message(Command(commands=["start", "help"]))
async def command_start_handler(message: types.Message):
    await message.answer("👋 Hello! I'm a bot created with aiogram v3.")

# Echo handler (for any other message)
@dp.message()
async def echo(message: types.Message):
    await message.answer(message.text)

# Entry point
async def main():
    print("🤖 Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
