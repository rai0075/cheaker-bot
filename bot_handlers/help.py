from aiogram import Router, types
from aiogram.filters import Command
from config import HELP_MSG

router = Router()

@router.message(Command("help"))
async def help_command(message: types.Message):
    await message.answer(HELP_MSG)
