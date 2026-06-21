from aiogram import Router
from aiogram.types import Message

from keyboards import stock_keyboard
from services.stock_service import get_stock_price, STOCKS
from services.analyzer import analyze_change

router = Router()


async def send_stock(message: Message, symbol: str):
    symbol = symbol.upper()
    try:
        data = await get_stock_price(symbol)
        analysis = analyze_change(data["change"])

        await message.answer(
            f"📈 {symbol}\n\n"
            f"Цена: ${data['price']}\n"
            f"Изменение за день: {data['change']}%\n\n"
            f"Тренд: {analysis['trend']}\n"
            f"Риск: {analysis['risk']}\n"
            f"Комментарий: {analysis['comment']}\n\n"
            f"Not financial advice."
        )

    except Exception:
        await message.answer(
            "Не смог получить данные по акции."
        )


@router.message(lambda message: message.text == "📈 Акции")
async def stocks_menu(message: Message):
    await message.answer(
        "📈 Акции\n\n"
        "Выбери акцию:",
        reply_markup=stock_keyboard
    )


@router.message(lambda message: message.text in STOCKS)
async def stock_button(message: Message):
    await send_stock(message, message.text)
