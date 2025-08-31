import os
import asyncio
from dotenv import load_dotenv
from openai import OpenAI
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Load variables from .env file
load_dotenv()

token = os.getenv("GITHUB_TOKEN")   # safer than os.environ[]
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
endpoint = "https://models.github.ai/inference"
model_name = "openai/gpt-4o"

client = OpenAI(
    base_url=endpoint,
    api_key=token,
)

# --- Store conversation context ---
class Reference:
    def __init__(self) -> None:
        self.response = ""

reference = Reference()
bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()

# --- Clear context ---
@dp.message(Command("clear"))
async def clear(message: types.Message):
    reference.response = ""
    await message.answer("✅ Cleared the conversation history.")

# --- Start command ---
@dp.message(Command("start"))
async def command_start_handler(message: types.Message):
    await message.answer("👋 Hello! I'm Tele Bot! Created by Sahil.\nHow can I help you?")

# --- Help command ---
@dp.message(Command("help"))
async def helper(message: types.Message):
    help_command = (
        "📖 Available commands:\n"
        "/start - Start the bot\n"
        "/help - Show this help message\n"
        "/clear - Clear the conversation history\n"
        "Just send any message and I'll respond using GPT-4o!"
    )
    await message.answer(help_command)

# --- ChatGPT Handler ---
@dp.message()
async def chatgpt(message: types.Message):
    print(f">>> USER: \n\t{message.text}")

    response = client.chat.completions.create(
        model=model_name,
        messages=[
            {"role": "system", "content": reference.response},
            {"role": "user", "content": message.text},
        ]
    )

    reply_text = response.choices[0].message.content
    reference.response = reply_text  # store last response
    print(f">>> chatGPT: \n\t{reply_text}")

    await message.answer(reply_text)

# --- Main entrypoint ---
async def main():
    print("🤖 Bot is running...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
