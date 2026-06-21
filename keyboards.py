from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="💰 Крипта"), KeyboardButton(text="📈 Акции")],
        [KeyboardButton(text="🔥 Top Ideas"), KeyboardButton(text="📰 Новости")],
        [KeyboardButton(text="🌍 Рынок сейчас"), KeyboardButton(text="❓ Помощь")],
    ],
    resize_keyboard=True
)

crypto_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="BTC"), KeyboardButton(text="ETH")],
        [KeyboardButton(text="SOL"), KeyboardButton(text="BNB")],
        [KeyboardButton(text="XRP"), KeyboardButton(text="ADA")],
        [KeyboardButton(text="DOGE"), KeyboardButton(text="AVAX")],
        [KeyboardButton(text="LINK"), KeyboardButton(text="SUI")],
        [KeyboardButton(text="📊 Analyze Coin")],
        [KeyboardButton(text="⬅️ Главное меню")],
    ],
    resize_keyboard=True
)

stock_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="NVDA"), KeyboardButton(text="AAPL")],
        [KeyboardButton(text="TSLA"), KeyboardButton(text="MSFT")],
        [KeyboardButton(text="⬅️ Главное меню")],
    ],
    resize_keyboard=True
)
