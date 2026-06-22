import asyncio

import aiohttp

from services.stock_service import get_stock_price, STOCKS as STOCK_SYMBOLS

STABLECOINS = {"USDT", "USDC", "DAI", "BUSD", "TUSD", "FDUSD", "USDE", "PYUSD"}

_R = {
    "ru": {
        "strong_rise":   "Сильный рост за 24ч: +{}%",
        "moderate_rise": "Рост за 24ч: +{}%",
        "small_rise":    "Небольшой рост: +{}%",
        "very_high_vol": "Очень высокий объём торгов",
        "high_vol":      "Высокий объём торгов",
        "active":        "Активная торговля",
        "top":           "Топ-{} по капитализации",
        "solid":         "Крепкая позиция: #{}",
        "momentum":      "Сильный моментум: рост + высокий объём",
    },
    "en": {
        "strong_rise":   "Strong 24h growth: +{}%",
        "moderate_rise": "24h growth: +{}%",
        "small_rise":    "Small growth: +{}%",
        "very_high_vol": "Very high trading volume",
        "high_vol":      "High trading volume",
        "active":        "Active trading",
        "top":           "Top-{} by market cap",
        "solid":         "Solid position: #{}",
        "momentum":      "Strong momentum: growth + high volume",
    },
}


def _r(lang: str, key: str) -> str:
    return _R.get(lang, _R["ru"]).get(key, _R["ru"].get(key, key))


async def _get_crypto_ideas(lang: str) -> list:
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 50,
        "page": 1,
        "sparkline": "false",
    }
    async with aiohttp.ClientSession() as session:
        async with session.get(url, params=params) as response:
            coins = await response.json()

    results = []
    for coin in coins:
        symbol = coin["symbol"].upper()
        if symbol in STABLECOINS:
            continue
        change     = coin["price_change_percentage_24h"] or 0.0
        volume     = coin["total_volume"] or 0
        market_cap = coin["market_cap"] or 1
        rank       = coin["market_cap_rank"] or 999
        vol_ratio  = volume / market_cap

        score   = 0
        reasons = []

        if change >= 5:
            score += 3
            reasons.append(_r(lang, "strong_rise").format(round(change, 1)))
        elif change >= 2:
            score += 2
            reasons.append(_r(lang, "moderate_rise").format(round(change, 1)))
        elif change > 0:
            score += 1
            reasons.append(_r(lang, "small_rise").format(round(change, 1)))

        if vol_ratio > 0.15:
            score += 3
            reasons.append(_r(lang, "very_high_vol"))
        elif vol_ratio > 0.08:
            score += 2
            reasons.append(_r(lang, "high_vol"))
        elif vol_ratio > 0.04:
            score += 1
            reasons.append(_r(lang, "active"))

        if rank <= 10:
            score += 1
            reasons.append(_r(lang, "top").format(rank))
        elif rank <= 30:
            reasons.append(_r(lang, "solid").format(rank))

        if change >= 3 and vol_ratio > 0.08:
            reasons.append(_r(lang, "momentum"))

        if score > 0 and reasons:
            results.append({
                "symbol":  symbol,
                "name":    coin["name"],
                "type":    "crypto",
                "score":   score,
                "reasons": reasons[:4],
            })

    return results


async def _score_stock(symbol: str, lang: str):
    try:
        data = await get_stock_price(symbol)
        change = data["change"]
        score   = 0
        reasons = []

        if change >= 5:
            score += 3
            reasons.append(_r(lang, "strong_rise").format(round(change, 1)))
        elif change >= 2:
            score += 2
            reasons.append(_r(lang, "moderate_rise").format(round(change, 1)))
        elif change > 0:
            score += 1
            reasons.append(_r(lang, "small_rise").format(round(change, 1)))

        if score > 0 and reasons:
            return {
                "symbol":  symbol,
                "name":    symbol,
                "type":    "stock",
                "score":   score,
                "reasons": reasons,
            }
    except Exception:
        pass
    return None


async def _get_stock_ideas(lang: str) -> list:
    results = await asyncio.gather(*[_score_stock(s, lang) for s in STOCK_SYMBOLS])
    return [r for r in results if r is not None]


async def get_top_ideas(lang: str = "ru") -> list:
    crypto_ideas, stock_ideas = await asyncio.gather(
        _get_crypto_ideas(lang),
        _get_stock_ideas(lang),
    )
    combined = crypto_ideas + stock_ideas
    combined.sort(key=lambda x: x["score"], reverse=True)
    return combined[:10]
