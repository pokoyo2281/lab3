
import asyncio
import os

from dotenv import load_dotenv
from aiogram import Bot, Dispatcher

from handlers import start, password, number


# Завантаження змінних середовища
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")


async def main():
    if not BOT_TOKEN:
        raise ValueError("Не знайдено BOT_TOKEN у файлі .env")

    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    # Підключення роутерів
    dp.include_router(start.router)
    dp.include_router(password.router)
    dp.include_router(number.router)

    print("Бот успішно запущений!")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()


# Точка входу
if __name__ == "__main__":
    asyncio.run(main())
