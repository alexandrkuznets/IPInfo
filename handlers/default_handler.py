from aiogram.filters.command import Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from loader import dp
from keyboard.reply_keyboard import start_keyboard

@dp.message(Command("start"))
async def cmd_start(message: Message, state: FSMContext):
    user_name = message.from_user.full_name
    await message.answer(f"Hello {user_name}", reply_markup=start_keyboard())
    await state.clear()