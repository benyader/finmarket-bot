import aiohttp

COIN_MAP = {
    "BTC": "bitcoin",
    "ETH": "ethereum",
    "SOL": "solana",
    "BNB": "binancecoin",
    "XRP": "ripple",
    "ADA": "cardano",
    "DOGE": "dogecoin",
    "AVAX": "avalanche-2",
    "LINK": "chainlink",
    "SUI": "sui",
}

COINS = tuple(COIN_MAP.keys())


async def get_crypto_price(symbol: str) -> dict:
    symbol = symbol.upper()
    coin_id = COIN_MAP.get(symbol)
    if not coin_id:
        raise ValueError(f"Unknown coin: {symbol}")

    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "ids": coin_id,
        "order": "market_cap_desc",
        "sparkline": "false",
    }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, params=params) as response:
            data = await response.json()

    if not data:
        raise ValueError("No data returned")

    coin = data[0]
    return {
        "price": coin["current_price"],
        "change": round(coin["price_change_percentage_24h"] or 0.0, 2),
        "volume": coin["total_volume"],
        "market_cap": coin["market_cap"],
        "rank": coin["market_cap_rank"],
    }
