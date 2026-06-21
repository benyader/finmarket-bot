import aiohttp

STABLECOINS = {"USDT", "USDC", "DAI", "BUSD", "TUSD", "FDUSD", "USDE", "PYUSD"}


async def get_top_ideas() -> list[dict]:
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

    scored = []
    for coin in coins:
        symbol = coin["symbol"].upper()
        if symbol in STABLECOINS:
            continue

        change = coin["price_change_percentage_24h"] or 0.0
        volume = coin["total_volume"] or 0
        market_cap = coin["market_cap"] or 1
        rank = coin["market_cap_rank"] or 999
        vol_ratio = volume / market_cap

        score = 0
        reasons = []

        if change >= 5:
            score += 3
            reasons.append(f"Сильный рост за 24ч: +{round(change, 1)}%")
        elif change >= 2:
            score += 2
            reasons.append(f"Рост за 24ч: +{round(change, 1)}%")
        elif change > 0:
            score += 1
            reasons.append(f"Небольшой рост: +{round(change, 1)}%")

        if vol_ratio > 0.15:
            score += 3
            reasons.append("Очень высокий объём торгов")
        elif vol_ratio > 0.08:
            score += 2
            reasons.append("Высокий объём торгов")
        elif vol_ratio > 0.04:
            score += 1
            reasons.append("Активная торговля")

        if rank <= 10:
            score += 1
            reasons.append(f"Топ-{rank} по капитализации")
        elif rank <= 30:
            reasons.append(f"Крепкая позиция: #{rank}")

        if change >= 3 and vol_ratio > 0.08:
            reasons.append("Сильный моментум: рост + высокий объём")

        if score > 0 and reasons:
            scored.append({
                "symbol": symbol,
                "name": coin["name"],
                "score": score,
                "reasons": reasons[:4],
            })

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:5]
