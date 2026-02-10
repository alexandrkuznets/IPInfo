from aiogram.fsm.state import StatesGroup, State


class StateIp(StatesGroup):
    input_ip = State()