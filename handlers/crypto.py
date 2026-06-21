from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards import crypto_keyboard
from services.crypto_service import get_crypto_price, COINS
from services.analyzer import analyze_change, analyze_coin

router = Router()

_last_coin: dict[int, str] = {}


async def send_price(message: Message, symbol: str):
    symbol = symbol.upper()
    try:
        data = await get_crypto_price(symbol)
        analysis = analyze_change(data["change"])
        _last_coin[message.from_user.id] = symbol

        await message.answer(
            f"📈 {symbol}\n\n"
            f"Цена: ${data['price']:,}\n"
            f"Изменение 24ч: {data['change']}%\n\n"
            f"Тренд: {analysis['trend']}\n"
            f"Риск: {analysis['risk']}\n"
            f"Комментарий: {analysis['comment']}\n\n"
            f"Not financial advice."
        )
    except Exception as e:
        await message.answer(f"Ошибка: {e}")


@router.message(lambda message: message.text == "💰 Крипта")
async def crypto_menu(message: Message):
    await message.answer("💰 Крипта\n\nВыбери монету:", reply_markup=crypto_keyboard)


@router.message(lambda message: message.text in COINS)
async def coin_button(message: Message):
    await send_price(message, message.text)


@router.message(Command("price"))
async def price_cmd(message: Message):
    args = message.text.split()
    if len(args) < 2:
        await message.answer("Пример:\n/price BTC")
        return
    await send_price(message, args[1])


@router.message(lambda message: message.text == "📊 Analyze Coin")
async def analyze_coin_btn(message: Message):
    symbol = _last_coin.get(message.from_user.id)
    if not symbol:
        await message.answer("Сначала выбери монету, потом нажми Analyze Coin.")
        return
    try:
        data = await get_crypto_price(symbol)
        result = analyze_coin(data)

        positives = "\n".join(f"✅ {p}" for p in result["positives"]) or "—"
        negatives = "\n".join(f"❌ {n}" for n in result["negatives"]) or "—"

        await message.answer(
            f"📊 Анализ: {symbol}\n\n"
            f"Вердикт: {result['verdict']}\n\n"
            f"Плюсы:\n{positives}\n\n"
            f"Минусы:\n{negatives}\n\n"
            f"💬 {result['explanation']}\n\n"
            f"Not financial advice."
        )
    except Exception:
        await message.answer("Не смог получить данные для анализа.")
