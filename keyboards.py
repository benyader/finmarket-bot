from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from services.i18n import LABELS, LANG_RU, BTN_LANG_RU, BTN_LANG_EN

lang_keyboard = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=BTN_LANG_RU), KeyboardButton(text=BTN_LANG_EN)]],
    resize_keyboard=True
)


def get_main_keyboard(lang: str = LANG_RU) -> ReplyKeyboardMarkup:
    lb = LABELS[lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=lb["crypto"]),    KeyboardButton(text=lb["stocks"])],
            [KeyboardButton(text=lb["top_ideas"]),    KeyboardButton(text=lb["news"])],
            [KeyboardButton(text=lb["ai_assistant"])],
            [KeyboardButton(text=lb["help"])],
        ],
        resize_keyboard=True
    )


def get_crypto_keyboard(lang: str = LANG_RU) -> ReplyKeyboardMarkup:
    lb = LABELS[lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="BTC"),  KeyboardButton(text="ETH")],
            [KeyboardButton(text="SOL"),  KeyboardButton(text="BNB")],
            [KeyboardButton(text="XRP"),  KeyboardButton(text="ADA")],
            [KeyboardButton(text="DOGE"), KeyboardButton(text="AVAX")],
            [KeyboardButton(text="LINK"), KeyboardButton(text="SUI")],
            [KeyboardButton(text=lb["analyze"])],
            [KeyboardButton(text=lb["back"])],
        ],
        resize_keyboard=True
    )


def get_stock_keyboard(lang: str = LANG_RU) -> ReplyKeyboardMarkup:
    lb = LABELS[lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="NVDA"),  KeyboardButton(text="AAPL")],
            [KeyboardButton(text="TSLA"),  KeyboardButton(text="MSFT")],
            [KeyboardButton(text="AMD"),   KeyboardButton(text="META")],
            [KeyboardButton(text="GOOGL"), KeyboardButton(text="AMZN")],
            [KeyboardButton(text="NFLX"),  KeyboardButton(text="COIN")],
            [KeyboardButton(text=lb["analyze_stock"])],
            [KeyboardButton(text=lb["back"])],
        ],
        resize_keyboard=True
    )


def get_ai_keyboard(lang: str = LANG_RU) -> ReplyKeyboardMarkup:
    lb = LABELS[lang]
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=lb["back"])],
        ],
        resize_keyboard=True
    )
