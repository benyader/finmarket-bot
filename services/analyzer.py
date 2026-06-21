def analyze_change(change: float) -> dict:
    if change >= 5:
        trend = "Сильный рост 📈"
        risk = "Высокий"
        comment = "Резкое движение вверх."
    elif change > 0:
        trend = "Небольшой рост 🟢"
        risk = "Средний"
        comment = "Спокойный рост."
    elif change == 0:
        trend = "Без изменений ➖"
        risk = "Низкий"
        comment = "Рынок стоит на месте."
    elif change > -5:
        trend = "Небольшое падение 🔴"
        risk = "Средний"
        comment = "Лёгкая просадка."
    else:
        trend = "Сильное падение 📉"
        risk = "Высокий"
        comment = "Резкое движение вниз."

    return {"trend": trend, "risk": risk, "comment": comment}


def analyze_coin(data: dict) -> dict:
    change = data["change"]
    volume = data.get("volume") or 0
    market_cap = data.get("market_cap") or 1
    rank = data.get("rank") or 999

    score = 0
    positives = []
    negatives = []

    if change >= 5:
        score += 2
        positives.append(f"Сильный рост за 24ч: +{change}%")
    elif change > 0:
        score += 1
        positives.append(f"Небольшой рост за 24ч: +{change}%")
    elif change > -5:
        score -= 1
        negatives.append(f"Небольшое падение за 24ч: {change}%")
    else:
        score -= 2
        negatives.append(f"Сильное падение за 24ч: {change}%")

    vol_ratio = volume / market_cap if market_cap else 0
    if vol_ratio > 0.15:
        score += 1
        positives.append("Высокая торговая активность")
    elif vol_ratio < 0.03:
        negatives.append("Низкий объём торгов")

    if rank <= 10:
        positives.append(f"Топ-{rank} по капитализации")
    elif rank <= 50:
        positives.append(f"Крепкая позиция в рынке: #{rank}")
    else:
        negatives.append(f"Низкая позиция по капитализации: #{rank}")

    if score >= 2:
        verdict = "Бычий 🐂"
        explanation = "Монета показывает силу: активная торговля и рост."
    elif score <= -2:
        verdict = "Медвежий 🐻"
        explanation = "Монета под давлением продавцов."
    else:
        verdict = "Нейтральный ➖"
        explanation = "Рынок не определился с направлением."

    return {
        "verdict": verdict,
        "positives": positives,
        "negatives": negatives,
        "explanation": explanation,
    }
