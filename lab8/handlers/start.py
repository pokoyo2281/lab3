
from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "Привіт! Я бот-генератор 🔐🎲\n\n"
        "Я вмію створювати випадкові паролі "
        "та генерувати випадкові числа.\n\n"
        "Доступні команди:\n"
        "/password — генератор паролів\n"
        "/number — генератор випадкових чисел\n"
        "/help — допомога"
    )


@router.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "Інструкція користування:\n\n"
        "🔐 /password — обери довжину пароля.\n"
        "🎲 /number — введи мінімальне та максимальне число.\n\n"
        "Бот автоматично створить результат."
    )
