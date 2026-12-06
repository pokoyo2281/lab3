
import secrets
import string

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

router = Router()


# Стани генератора паролів
class PasswordStates(StatesGroup):
    waiting_for_length = State()


@router.message(Command("password"))
async def password_command(message: Message, state: FSMContext):
    await state.set_state(PasswordStates.waiting_for_length)

    await message.answer(
        "🔐 Генератор паролів\n\n"
        "Введіть бажану кількість символів у паролі "
        "(від 4 до 128):"
    )


@router.message(PasswordStates.waiting_for_length)
async def generate_password(message: Message, state: FSMContext):
    try:
        length = int(message.text)

        if length < 4 or length > 128:
            await message.answer(
                "Будь ласка, введіть число від 4 до 128."
            )
            return

        characters = string.ascii_letters + string.digits + string.punctuation

        password = "".join(
            secrets.choice(characters) for _ in range(length)
        )

        await state.clear()

        await message.answer(
            f"🔐 Ваш випадковий пароль:\n\n"
            f"<code>{password}</code>\n\n"
            f"Кількість символів: {length}",
            parse_mode="HTML"
        )

    except ValueError:
        await message.answer(
            "Помилка! Введіть довжину пароля числом."
        )
