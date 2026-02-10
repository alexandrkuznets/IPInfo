from aiogram.filters import CommandObject
from aiogram import Router, F
from aiogram.fsm.context import FSMContext

from loader import dp
from aiogram.filters.command import Command
from aiogram.types import Message, ReplyKeyboardRemove
from api.api_ip import get_info_ip, get_my_ip
from state.states import StateIp
from utils.check_ip import check_ip, parse_info

router = Router()

@dp.message(F.text == "IP")
async def input_ip(message: Message, state: FSMContext):
    await message.answer("<b>Введи IP</b>", reply_markup=ReplyKeyboardRemove())
    await state.set_state(StateIp.input_ip)


@dp.message(StateIp.input_ip)
async def output_ip(message: Message):
    if check_ip(message.text):
        result_list = await get_info_ip(message.text)
        result = parse_info(result_list)
        for res in result:
            await message.answer(str(res))
    else:
        await message.answer("Некорректный IP")

@dp.message(F.text == "Мой IP")
async def output_my_ip(message: Message):
    result_dict = await get_my_ip()
    result = parse_info(result_dict)
    await message.answer(result)
