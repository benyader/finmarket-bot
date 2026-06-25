import traceback

from aiogram import Router
from aiogram.types import Message

from services.i18n import t, user_lang, get_lang, all_labels
from services.ai_service import ask_gemini
from services.ai_context_service import build_market_context
from keyboards import get_ai_keyboard, get_main_keyboard, lang_keyboard

router = Router()

_ai_users: set = set()


def _is_main_menu_button(text: str | None) -> bool:
    if not text:
        return False
    menu_keys = ("crypto", "stocks", "top_ideas", "news", "help")
    return any(text in all_labels(key) for key in menu_keys)


@router.message(lambda m: m.text in all_labels("ai_assistant"))
async def enter_ai_mode(message: Message):
    uid = message.from_user.id
    _ai_users.add(uid)
    lang = user_lang(uid)
    await message.answer(t(uid, "ai_enter"), reply_markup=get_ai_keyboard(lang))


@router.message(lambda m: m.from_user.id in _ai_users)
async def handle_ai_message(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)

    if (message.text or "").strip().lower() == "/start":
        _ai_users.discard(uid)
        if get_lang(uid) is None:
            await message.answer(t(uid, "choose_lang"), reply_markup=lang_keyboard)
            return
        await message.answer(t(uid, "start"), reply_markup=get_main_keyboard(lang))
        return

    if message.text in all_labels("back"):
        _ai_users.discard(uid)
        await message.answer(t(uid, "main_menu"), reply_markup=get_main_keyboard(lang))
        return

    if _is_main_menu_button(message.text):
        _ai_users.discard(uid)
        await message.answer(t(uid, "main_menu"), reply_markup=get_main_keyboard(lang))
        return

    await message.answer(t(uid, "ai_thinking"))

    try:
        context = await build_market_context(message.text or "")
        response = await ask_gemini(message.text or "", context, lang)
    except Exception as e:
        print(f"[AI ERROR] {e}")
        traceback.print_exc()
        await message.answer(t(uid, "ai_error"))
        return

    if response == "NOT_FINANCE":
        await message.answer(t(uid, "ai_not_finance"))
    elif response == "AI_QUOTA_EXCEEDED":
        await message.answer(t(uid, "ai_quota_exceeded"))
    elif response == "AI_TIMEOUT":
        await message.answer(t(uid, "ai_timeout"))
    elif response == "AI_ERROR":
        await message.answer(t(uid, "ai_error"))
    else:
        await message.answer(response)
