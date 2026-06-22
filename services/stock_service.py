import aiohttp

STOCKS = {"AAPL", "NVDA", "TSLA", "MSFT", "AMD", "META", "GOOGL", "AMZN", "NFLX", "COIN"}


async def get_stock_price(symbol: str) -> dict:
    symbol = symbol.upper()
    if symbol not in STOCKS:
        raise ValueError("Unknown stock symbol")

    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=5d&interval=1d"
    headers = {"User-Agent": "Mozilla/5.0"}

    async with aiohttp.ClientSession(headers=headers) as session:
        async with session.get(url) as response:
            data = await response.json()

    result = data["chart"]["result"][0]
    quote = result["indicators"]["quote"][0]

    closes  = [p for p in quote.get("close",  []) if p is not None]
    volumes = [v for v in quote.get("volume", []) if v is not None]

    if len(closes) < 2:
        raise ValueError("Stock data not available")

    previous_close = closes[-2]
    price  = closes[-1]
    volume = volumes[-1] if volumes else 0
    change = (price - previous_close) / previous_close * 100

    return {
        "price":  round(price, 2),
        "change": round(change, 2),
        "volume": volume,
    }
