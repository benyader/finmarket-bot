from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from services.i18n import t, user_lang, all_labels
from services.crypto_service import get_crypto_price, COINS
from services.analyzer import analyze_change, analyze_coin
from keyboards import get_crypto_keyboard

router = Router()

_last_coin: dict = {}


async def send_price(message: Message, symbol: str):
    uid = message.from_user.id
    lang = user_lang(uid)
    symbol = symbol.upper()
    try:
        data = await get_crypto_price(symbol)
        analysis = analyze_change(data["change"], lang)
        _last_coin[uid] = symbol
        await message.answer(
            f"📈 {symbol}\n\n"
            f"{t(uid, 'price_label')}: ${data['price']:,}\n"
            f"{t(uid, 'change_label')}: {data['change']}%\n\n"
            f"{t(uid, 'trend_label')}: {analysis['trend']}\n"
            f"{t(uid, 'risk_label')}: {analysis['risk']}\n"
            f"{t(uid, 'comment_label')}: {analysis['comment']}\n\n"
            f"Not financial advice."
        )
    except Exception:
        await message.answer(t(uid, "crypto_error"))


@router.message(lambda m: m.text in all_labels("crypto"))
async def crypto_menu(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    await message.answer(t(uid, "crypto_menu"), reply_markup=get_crypto_keyboard(lang))


@router.message(lambda m: m.text in COINS)
async def coin_button(message: Message):
    await send_price(message, message.text)


@router.message(Command("price"))
async def price_cmd(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer(t(message.from_user.id, "price_usage"))
        return
    await send_price(message, args[1])


@router.message(lambda m: m.text == "📊 Analyze Coin")
async def analyze_coin_btn(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    symbol = _last_coin.get(uid)
    if not symbol:
        await message.answer(t(uid, "analyze_no_coin"))
        return
    try:
        data = await get_crypto_price(symbol)
        result = analyze_coin(data, lang)
        positives = "\n".join(f"✅ {p}" for p in result["positives"]) or "—"
        negatives = "\n".join(f"❌ {n}" for n in result["negatives"]) or "—"
        await message.answer(
            f"{t(uid, 'analyze_header').format(symbol=symbol)}\n\n"
            f"{t(uid, 'verdict_label')}: {result['verdict']}\n\n"
            f"{t(uid, 'positives_label')}:\n{positives}\n\n"
            f"{t(uid, 'negatives_label')}:\n{negatives}\n\n"
            f"💬 {result['explanation']}\n\n"
            f"Not financial advice."
        )
    except Exception:
        await message.answer(t(uid, "analyze_error"))
