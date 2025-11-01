import os
import random
import asyncio
from dotenv import load_dotenv
from aiogram import Bot ,Router, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

load_dotenv()
TOKEN= os.environ.get("TELEGRAM_BOT_TOKEN")

bot=Bot(TOKEN)
router=Router()

QUIZ = [
    {"emojis":"👒🏴‍☠️","answer":["ванпис","onepiece"]},
    {"emojis":"🚢🏃","answer":["план побега","plan pobega"]},
    {"emojis":"🦽+🧑‍🦯","answer":["1+1","1+1"]},
    {"emojis":"🧟🔫🙋","answer":["эпидемия","The epidemic"]},
    {"emojis":"🧑‍🦰🕷️","answer":["человек паук","spider man"]},
    {"emojis":"🧓+👦","answer":["рик и морти","rick and morti"]},
    {"emojis":"👨👮🗡️","answer":["декстер","dexter"]},
]

SESSION ={}




async def send_round(message: Message):
    item = random.choice(QUIZ)
    await message.answer(f"загадка: {item["emojis"]}")


@router.message(CommandStart())
async def start(message: Message):
    uid = message.from_user.id
    #print(uid)
    SESSION[uid] = {
        
    }
    print(SESSION[uid])
    await message.answer("блинчики")
    await send_round(message)


@router.message()
async def on_text(message:Message):
    user_text =message.text.lower().strip()
    ok = any(user_text in a["answer"] for a in QUIZ)

    if ok:
        await message.answer("true")
    else:
        await message.answer("false")

async def main():
    dp=Dispatcher()
    dp.include_router(router)
    print("work")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())