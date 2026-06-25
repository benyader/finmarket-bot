import re

from services.crypto_service import get_crypto_price, COIN_MAP
from services.stock_service import get_stock_price, STOCKS

_CRYPTO_SYMBOLS = set(COIN_MAP.keys())
_STOCK_SYMBOLS = set(STOCKS)


async def build_market_context(text: str) -> str:
    words = set(re.findall(r'\b[A-Z]{2,6}\b', text.upper()))

    found_crypto = words & _CRYPTO_SYMBOLS
    found_stocks = words & _STOCK_SYMBOLS

    if not found_crypto and not found_stocks:
        return ""

    lines = []

    for symbol in found_crypto:
        try:
            data = await get_crypto_price(symbol)
            lines.append(f"{symbol} (crypto): ${data['price']:,}, 24h: {data['change']}%")
        except Exception:
            pass

    for symbol in found_stocks:
        try:
            data = await get_stock_price(symbol)
            lines.append(f"{symbol} (stock): ${data['price']:,}, daily: {data['change']}%")
        except Exception:
            pass

    return "\n".join(lines)
