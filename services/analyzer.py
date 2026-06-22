_T = {
    "ru": {
        "strong_up":     "Сильный рост 📈",
        "small_up":      "Небольшой рост 🟢",
        "no_change":     "Без изменений ➖",
        "small_down":    "Небольшое падение 🔴",
        "strong_down":   "Сильное падение 📉",
        "risk_high":     "Высокий",
        "risk_medium":   "Средний",
        "risk_low":      "Низкий",
        "c_strong_up":   "Резкое движение вверх.",
        "c_small_up":    "Спокойный рост.",
        "c_no_change":   "Рынок стоит на месте.",
        "c_small_down":  "Лёгкая просадка.",
        "c_strong_down": "Резкое движение вниз.",
        "bull":          "Бычий 🐂",
        "bear":          "Медвежий 🐻",
        "neutral":       "Нейтральный ➖",
        "ex_bull":       "Монета показывает силу: активная торговля и рост.",
        "ex_bear":       "Монета под давлением продавцов.",
        "ex_neutral":    "Рынок не определился с направлением.",
        "r_strong_up":   "Сильный рост за 24ч: +{}%",
        "r_small_up":    "Небольшой рост за 24ч: +{}%",
        "r_small_down":  "Небольшое падение за 24ч: {}%",
        "r_strong_down": "Сильное падение за 24ч: {}%",
        "r_high_vol":    "Очень высокий объём торгов",
        "r_med_vol":     "Высокий объём торгов",
        "r_low_vol":     "Низкий объём торгов",
        "r_top_rank":    "Топ-{} по капитализации",
        "r_solid_rank":  "Крепкая позиция в рынке: #{}",
        "r_low_rank":    "Низкая позиция по капитализации: #{}",
        "r_momentum":    "Сильный моментум: рост + высокий объём",
    },
    "en": {
        "strong_up":     "Strong Rise 📈",
        "small_up":      "Small Rise 🟢",
        "no_change":     "No Change ➖",
        "small_down":    "Small Drop 🔴",
        "strong_down":   "Strong Drop 📉",
        "risk_high":     "High",
        "risk_medium":   "Medium",
        "risk_low":      "Low",
        "c_strong_up":   "Sharp upward movement.",
        "c_small_up":    "Calm growth.",
        "c_no_change":   "Market is standing still.",
        "c_small_down":  "Slight pullback.",
        "c_strong_down": "Sharp downward movement.",
        "bull":          "Bullish 🐂",
        "bear":          "Bearish 🐻",
        "neutral":       "Neutral ➖",
        "ex_bull":       "The coin shows strength: active trading and growth.",
        "ex_bear":       "The coin is under selling pressure.",
        "ex_neutral":    "The market hasn't decided on a direction.",
        "r_strong_up":   "Strong 24h growth: +{}%",
        "r_small_up":    "Moderate 24h growth: +{}%",
        "r_small_down":  "Moderate 24h drop: {}%",
        "r_strong_down": "Strong 24h drop: {}%",
        "r_high_vol":    "Very high trading volume",
        "r_med_vol":     "High trading volume",
        "r_low_vol":     "Low trading volume",
        "r_top_rank":    "Top-{} by market cap",
        "r_solid_rank":  "Solid market position: #{}",
        "r_low_rank":    "Low market cap position: #{}",
        "r_momentum":    "Strong momentum: growth + high volume",
    },
}


def _s(lang: str, key: str) -> str:
    return _T.get(lang, _T["ru"]).get(key, _T["ru"].get(key, key))


def analyze_change(change: float, lang: str = "ru") -> dict:
    if change >= 5:
        trend, risk, comment = _s(lang, "strong_up"), _s(lang, "risk_high"), _s(lang, "c_strong_up")
    elif change > 0:
        trend, risk, comment = _s(lang, "small_up"), _s(lang, "risk_medium"), _s(lang, "c_small_up")
    elif change == 0:
        trend, risk, comment = _s(lang, "no_change"), _s(lang, "risk_low"), _s(lang, "c_no_change")
    elif change > -5:
        trend, risk, comment = _s(lang, "small_down"), _s(lang, "risk_medium"), _s(lang, "c_small_down")
    else:
        trend, risk, comment = _s(lang, "strong_down"), _s(lang, "risk_high"), _s(lang, "c_strong_down")
    return {"trend": trend, "risk": risk, "comment": comment}


def analyze_coin(data: dict, lang: str = "ru") -> dict:
    change     = data["change"]
    volume     = data.get("volume") or 0
    market_cap = data.get("market_cap") or 1
    rank       = data.get("rank") or 999

    score     = 0
    positives = []
    negatives = []

    if change >= 5:
        score += 2
        positives.append(_s(lang, "r_strong_up").format(change))
    elif change > 0:
        score += 1
        positives.append(_s(lang, "r_small_up").format(change))
    elif change > -5:
        score -= 1
        negatives.append(_s(lang, "r_small_down").format(change))
    else:
        score -= 2
        negatives.append(_s(lang, "r_strong_down").format(change))

    vol_ratio = volume / market_cap if market_cap else 0
    if vol_ratio > 0.15:
        score += 1
        positives.append(_s(lang, "r_high_vol"))
    elif vol_ratio < 0.03:
        negatives.append(_s(lang, "r_low_vol"))

    if rank <= 10:
        positives.append(_s(lang, "r_top_rank").format(rank))
    elif rank <= 50:
        positives.append(_s(lang, "r_solid_rank").format(rank))
    else:
        negatives.append(_s(lang, "r_low_rank").format(rank))

    if score >= 2:
        verdict, explanation = _s(lang, "bull"), _s(lang, "ex_bull")
    elif score <= -2:
        verdict, explanation = _s(lang, "bear"), _s(lang, "ex_bear")
    else:
        verdict, explanation = _s(lang, "neutral"), _s(lang, "ex_neutral")

    return {"verdict": verdict, "positives": positives, "negatives": negatives, "explanation": explanation}
