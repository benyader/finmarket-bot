import aiohttp
import xml.etree.ElementTree as ET

POSITIVE_WORDS = {
    "etf": "ETF news drives institutional interest.",
    "inflow": "Capital inflows signal growing confidence.",
    "adoption": "Wider adoption increases network value.",
    "partnership": "Partnerships expand ecosystem reach.",
    "approval": "Regulatory approval reduces uncertainty.",
    "launch": "New launches attract attention and investment.",
}

NEGATIVE_WORDS = {
    "hack": "Security breaches damage trust and cause sell-offs.",
    "exploit": "Exploits can drain funds and shake confidence.",
    "lawsuit": "Legal pressure creates regulatory uncertainty.",
    "ban": "Bans restrict access and reduce demand.",
    "crash": "Crashes trigger panic selling.",
    "outflow": "Outflows indicate capital leaving the market.",
}

SOURCES = [
    ("CoinDesk", "https://www.coindesk.com/arc/outboundfeeds/rss/"),
    ("Cointelegraph", "https://cointelegraph.com/rss"),
]


def _classify(title: str) -> tuple:
    lower = title.lower()
    for word, why in NEGATIVE_WORDS.items():
        if word in lower:
            return "🔴 Negative", why
    for word, why in POSITIVE_WORDS.items():
        if word in lower:
            return "🟢 Positive", why
    return "🟡 Neutral", "Monitor for further developments."


async def _fetch_rss(session: aiohttp.ClientSession, source: str, url: str) -> list:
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
            impact, why = _classify(title)
            items.append({"title": title, "source": source, "impact": impact, "why": why})
            if len(items) >= 3:
                break
        return items
    except Exception:
        return []


async def get_crypto_news() -> list:
    async with aiohttp.ClientSession() as session:
        results = []
        for source, url in SOURCES:
            items = await _fetch_rss(session, source, url)
            results.extend(items)
    if not results:
        raise RuntimeError("Failed to fetch news from all sources.")
    return results[:5]
