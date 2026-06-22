from aiogram import Router
from aiogram.types import Message

from services.i18n import t, user_lang, all_labels
from services.stock_service import get_stock_price, STOCKS
from services.analyzer import analyze_change
from keyboards import get_stock_keyboard

router = Router()

_last_stock: dict = {}


async def send_stock(message: Message, symbol: str):
    uid = message.from_user.id
    lang = user_lang(uid)
    symbol = symbol.upper()
    try:
        data = await get_stock_price(symbol)
        analysis = analyze_change(data["change"], lang)
        _last_stock[uid] = symbol
        await message.answer(
            f"📈 {symbol}\n\n"
            f"{t(uid, 'price_label')}: ${data['price']:,}\n"
            f"{t(uid, 'stock_change')}: {data['change']}%\n\n"
            f"{t(uid, 'trend_label')}: {analysis['trend']}\n"
            f"{t(uid, 'risk_label')}: {analysis['risk']}\n"
            f"{t(uid, 'comment_label')}: {analysis['comment']}\n\n"
            f"Not financial advice."
        )
    except Exception:
        await message.answer(t(uid, "stock_error"))


@router.message(lambda m: m.text in all_labels("stocks"))
async def stocks_menu(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    await message.answer(t(uid, "stocks_menu"), reply_markup=get_stock_keyboard(lang))


@router.message(lambda m: m.text in STOCKS)
async def stock_button(message: Message):
    await send_stock(message, message.text)


@router.message(lambda m: m.text == "📊 Analyze Stock")
async def analyze_stock_btn(message: Message):
    uid = message.from_user.id
    lang = user_lang(uid)
    symbol = _last_stock.get(uid)
    if not symbol:
        await message.answer(t(uid, "analyze_stock_no_stock"))
        return
    try:
        data = await get_stock_price(symbol)
        change = data["change"]
        analysis = analyze_change(change, lang)

        if change > 0:
            positives = f"✅ {t(uid, 'daily_gain').format(change=change)}"
            risks = "—"
        elif change < 0:
            positives = "—"
            risks = f"⚠️ {t(uid, 'daily_loss').format(change=change)}"
        else:
            positives = "—"
            risks = "—"

        await message.answer(
            f"{t(uid, 'analyze_stock_header').format(symbol=symbol)}\n\n"
            f"{t(uid, 'price_label')}: ${data['price']:,}\n"
            f"{t(uid, 'stock_change')}: {change}%\n"
            f"{t(uid, 'market_signal_label')}: {analysis['trend']}\n\n"
            f"{t(uid, 'positives_label')}:\n{positives}\n\n"
            f"{t(uid, 'risks_label')}:\n{risks}\n\n"
            f"💬 {analysis['comment']}\n\n"
            f"⚠️ Not financial advice."
        )
    except Exception:
        await message.answer(t(uid, "analyze_error"))
