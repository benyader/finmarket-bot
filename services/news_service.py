import asyncio
import aiohttp
import xml.etree.ElementTree as ET

from deep_translator import GoogleTranslator

_translation_cache: dict = {}

_IMPACT = {
    "ru": {"positive": "🟢 Позитивно", "neutral": "🟡 Нейтрально", "negative": "🔴 Негативно"},
    "en": {"positive": "🟢 Positive",   "neutral": "🟡 Neutral",    "negative": "🔴 Negative"},
}

_POSITIVE_WHY = {
    "ru": {
        "etf":         "ETF-новости привлекают институциональный интерес.",
        "inflow":      "Приток капитала сигнализирует о росте доверия.",
        "adoption":    "Широкое принятие увеличивает ценность сети.",
        "partnership": "Партнёрства расширяют экосистему.",
        "approval":    "Регуляторное одобрение снижает неопределённость.",
        "launch":      "Новые запуски привлекают внимание и инвестиции.",
    },
    "en": {
        "etf":         "ETF-related news often drives institutional interest.",
        "inflow":      "Capital inflows signal growing market confidence.",
        "adoption":    "Wider adoption increases network value.",
        "partnership": "Partnerships expand ecosystem reach.",
        "approval":    "Regulatory approval reduces uncertainty.",
        "launch":      "New launches attract attention and investment.",
    },
}

_NEGATIVE_WHY = {
    "ru": {
        "hack":    "Взломы подрывают доверие и вызывают распродажи.",
        "exploit": "Эксплойты могут опустошить средства.",
        "lawsuit": "Судебные иски создают регуляторную неопределённость.",
        "ban":     "Запреты ограничивают доступ и снижают спрос.",
        "crash":   "Обвалы провоцируют паническую продажу.",
        "outflow": "Отток капитала означает уход денег с рынка.",
    },
    "en": {
        "hack":    "Security breaches damage trust and cause sell-offs.",
        "exploit": "Exploits can drain funds and shake confidence.",
        "lawsuit": "Legal pressure creates regulatory uncertainty.",
        "ban":     "Bans restrict access and reduce demand.",
        "crash":   "Crashes trigger panic selling.",
        "outflow": "Outflows indicate capital leaving the market.",
    },
}

_NEUTRAL_WHY = {
    "ru": "Следим за развитием событий.",
    "en": "Monitor for further developments.",
}

SOURCES = [
    ("CoinDesk", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
    ("Cointelegraph", "https://cointelegraph.com/rss"),
]


async def _translate_to_ru(text: str) -> str:
    if text in _translation_cache:
        return _translation_cache[text]
    try:
        translated = await asyncio.to_thread(
            lambda: GoogleTranslator(source="auto", target="ru").translate(text)
        )
        _translation_cache[text] = translated
        return translated
    except Exception:
        return text


def _classify(title: str, lang: str) -> tuple:
    lower = title.lower()
    whys = _NEGATIVE_WHY.get(lang, _NEGATIVE_WHY["en"])
    for word, why in whys.items():
        if word in lower:
            return _IMPACT[lang]["negative"], why
    whys = _POSITIVE_WHY.get(lang, _POSITIVE_WHY["en"])
    for word, why in whys.items():
        if word in lower:
            return _IMPACT[lang]["positive"], why
    return _IMPACT[lang]["neutral"], _NEUTRAL_WHY.get(lang, _NEUTRAL_WHY["en"])


async def _fetch_rss(session: aiohttp.ClientSession, source: str, url: str, lang: str) -> list:
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as resp:
            text = await resp.text()
        root = ET.fromstring(text)
        items = []
        for item in root.iter("item"):
            title_el = item.find("title")
            if title_el is None or not title_el.text:
                continue
            title = title_el.text.strip()
            if lang == "ru":
                title = await _translate_to_ru(title)
            impact, why = _classify(title, lang)
            items.append({"title": title, "source": source, "impact": impact, "why": why})
            if len(items) >= 3:
                break
        return items
    except Exception:
        return []


async def get_crypto_news(lang: str = "en") -> list:
    async with aiohttp.ClientSession() as session:
        results = []
        for source, url in SOURCES:
            items = await _fetch_rss(session, source, url, lang)
            results.extend(items)
    if not results:
        raise RuntimeError("Failed to fetch news from all sources.")
    return results[:5]
