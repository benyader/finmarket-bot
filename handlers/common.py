from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from services.i18n import t, user_lang, get_lang, all_labels
from services.top_ideas_service import get_top_ideas
from services.news_service import get_crypto_news
from keyboards import get_main_keyboard, lang_keyboard

router = Router()


@router.message(Command("start"))
async def start_cmd(message: Message):
    uid = message.from_user.id
    if get_lang(uid) is None:
        await message.answer(t(uid, "choose_lang"), reply_markup=lang_keyboard)
        return
    lang = user_lang(uid)
    await message.answer(t(uid, "start"), reply_markup=get_main_keyboard(lang))


@router.message(lambda m: m.text in all_labels("back"))
async def back_to_main(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    await message.answer(t(uid, "main_menu"), reply_markup=get_main_keyboard(lang))


@router.message(lambda m: m.text in all_labels("top_ideas"))
async def top_ideas_handler(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    await message.answer(t(uid, "top_ideas_loading"))
    try:
        ideas = await get_top_ideas(lang)
        if not ideas:
            await message.answer(t(uid, "top_ideas_no_data"))
            return
        reasons_label = t(uid, "top_ideas_reasons")
        lines = [t(uid, "top_ideas_header")]
        for i, idea in enumerate(ideas, 1):
            if idea["type"] == "stock":
                label = f"📈 {idea['symbol']}"
            else:
                label = f"🪙 {idea['symbol']} ({idea['name']})"
            reasons = "\n".join(f"- {r}" for r in idea["reasons"])
            lines.append(f"{i}. {label}\n\n{reasons_label}:\n{reasons}")
        lines.append(t(uid, "top_ideas_disclaimer"))
        await message.answer("\n\n".join(lines))
    except Exception:
        await message.answer(t(uid, "top_ideas_error"))


@router.message(lambda m: m.text in all_labels("news"))
async def news_menu(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    await message.answer(t(uid, "news_loading"))
    try:
        news = await get_crypto_news(lang)
        lines = ["📰 Crypto News\n"]
        for i, item in enumerate(news, 1):
            lines.append(
                f"{i}. {item['title']}\n"
                f"{t(uid, 'news_source')}: {item['source']}\n"
                f"{t(uid, 'news_impact')}: {item['impact']}\n"
                f"{t(uid, 'news_why')}: {item['why']}"
            )
        await message.answer("\n\n".join(lines))
    except Exception:
        await message.answer(t(uid, "news_error"))


@router.message(lambda m: m.text in all_labels("help"))
async def help_menu(message: Message):
    uid = message.from_user.id
    await message.answer(t(uid, "help_text"))
