
import random

from aiogram import Router
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

router = Router()


# Стани генератора чисел
class NumberStates(StatesGroup):
    waiting_for_min = State()
    waiting_for_max = State()


@router.message(Command("number"))
async def number_command(message: Message, state: FSMContext):
    await state.set_state(NumberStates.waiting_for_min)

    await message.answer(
        "🎲 Генератор випадкових чисел\n\n"
        "Введіть мінімальне число:"
    )


@router.message(NumberStates.waiting_for_min)
async def get_min_number(message: Message, state: FSMContext):
    try:
        min_number = int(message.text)

        await state.update_data(min_number=min_number)
        await state.set_state(NumberStates.waiting_for_max)

        await message.answer(
            "Тепер введіть максимальне число:"
        )

    except ValueError:
        await message.answer("Будь ласка, введіть ціле число.")


@router.message(NumberStates.waiting_for_max)
async def get_max_number(message: Message, state: FSMContext):
    try:
        max_number = int(message.text)

        data = await state.get_data()
        min_number = data["min_number"]

        if max_number < min_number:
            await message.answer(
                "Помилка! Максимальне число не може бути "
                "меншим за мінімальне. Спробуйте ще раз:"
            )
            return

        result = random.randint(min_number, max_number)

        await state.clear()

        await message.answer(
            f"🎲 Випадкове число: {result}\n\n"
            f"Мінімальне число: {min_number}\n"
            f"Максимальне число: {max_number}"
        )

    except ValueError:
        await message.answer("Будь ласка, введіть ціле число.")