from aiogram import Router
from aiogram.types import Message

from services.i18n import BTN_LANG_RU, BTN_LANG_EN, set_lang, LANG_RU, LANG_EN, t, user_lang
from keyboards import get_main_keyboard

router = Router()


@router.message(lambda m: m.text == BTN_LANG_RU)
async def set_russian(message: Message):
    uid = message.from_user.id
    set_lang(uid, LANG_RU)
    await message.answer(t(uid, "lang_set"))
    await message.answer(t(uid, "start"), reply_markup=get_main_keyboard(LANG_RU))


@router.message(lambda m: m.text == BTN_LANG_EN)
async def set_english(message: Message):
    uid = message.from_user.id
    set_lang(uid, LANG_EN)
    await message.answer(t(uid, "lang_set"))
    await message.answer(t(uid, "start"), reply_markup=get_main_keyboard(LANG_EN))
