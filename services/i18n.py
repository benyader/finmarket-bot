_user_lang: dict = {}

LANG_RU = "ru"
LANG_EN = "en"

BTN_LANG_RU = "🇷🇺 Русский"
BTN_LANG_EN = "🇺🇸 English"

LABELS = {
    LANG_RU: {
        "crypto":        "💰 Крипта",
        "stocks":        "📈 Акции",
        "top_ideas":     "🔥 Top Ideas",
        "news":          "📰 Новости",
        "ai_assistant":  "🤖 ИИ-ассистент",
        "help":          "❓ Помощь",
        "back":          "⬅️ Главное меню",
        "analyze":       "📊 Analyze Coin",
        "analyze_stock": "📊 Analyze Stock",
    },
    LANG_EN: {
        "crypto":        "💰 Crypto",
        "stocks":        "📈 Stocks",
        "top_ideas":     "🔥 Top Ideas",
        "news":          "📰 News",
        "ai_assistant":  "🤖 AI Assistant",
        "help":          "❓ Help",
        "back":          "⬅️ Main Menu",
        "analyze":       "📊 Analyze Coin",
        "analyze_stock": "📊 Analyze Stock",
    },
}

STRINGS = {
    LANG_RU: {
        "choose_lang":            "Выберите язык / Choose language:",
        "lang_set":               "Язык установлен: Русский 🇷🇺",
        "start":                  (
            "🚀 FinMarket Assistant\n\n"
            "Выбери раздел:\n"
            "💰 Крипта — монеты, цена и анализ\n"
            "📈 Акции — тикеры, цена и анализ\n"
            "🔥 Top Ideas — лучшие идеи по данным\n"
            "📰 Новости — рыночные новости\n"
            "🤖 ИИ-ассистент — задай вопрос рынку\n"
            "❓ Помощь — почти бесполезная кнопка\n\n"
            "⚠️ Не финансовый совет."
        ),
        "main_menu":              "🏠 Главное меню",
        "crypto_menu":            "💰 Крипта\n\nВыбери монету:",
        "price_label":            "Цена",
        "change_label":           "Изменение 24ч",
        "trend_label":            "Тренд",
        "risk_label":             "Риск",
        "comment_label":          "Комментарий",
        "crypto_error":           "Не смог получить данные по монете.",
        "price_usage":            "Выбери монету из списка.",
        "stocks_menu":            "📈 Акции\n\nВыбери акцию:",
        "stock_change":           "Изменение за день",
        "stock_error":            "Не смог получить данные по акции.",
        "analyze_no_coin":        "Сначала выбери монету, потом нажми Analyze Coin.",
        "analyze_stock_no_stock": "Сначала выбери акцию, потом нажми Analyze Stock.",
        "analyze_header":         "📊 Анализ: {symbol}",
        "analyze_stock_header":   "📊 {symbol} — Анализ",
        "market_signal_label":    "Сигнал",
        "verdict_label":          "Вердикт",
        "positives_label":        "Плюсы",
        "risks_label":            "Риски",
        "negatives_label":        "Минусы",
        "conclusion_label":       "Вывод",
        "analyze_error":          "Не смог получить данные для анализа.",
        "daily_gain":             "Рост за день: +{change}%",
        "daily_loss":             "Снижение за день: {change}%",
        "top_ideas_loading":      "⏳ Анализирую рынок...",
        "top_ideas_no_data":      "Нет интересных идей прямо сейчас.",
        "top_ideas_header":       "🔥 Лучшие идеи по данным\n",
        "top_ideas_disclaimer":   "Скринер на основе данных. Не предсказание.\n⚠️ Не финансовый совет.",
        "top_ideas_reasons":      "Причины",
        "top_ideas_error":        "Не смог получить данные.",
        "news_loading":           "⏳ Загружаю новости...",
        "news_source":            "Источник",
        "news_impact":            "Влияние",
        "news_why":               "Почему важно",
        "news_error":             "Не смог загрузить новости. Попробуй позже.",
        "ai_enter":               "🤖 ИИ-ассистент\n\nЗадай финансовый вопрос.\nДля выхода нажми ⬅️ Главное меню.",
        "ai_thinking":            "⏳ Думаю...",
        "ai_not_finance":         "Я отвечаю только на финансовые и рыночные вопросы.",
        "ai_quota_exceeded":      "⚠️ Лимит Gemini закончился. Попробуй позже.",
        "ai_timeout":             "⏳ Gemini долго не отвечает. Попробуй ещё раз чуть позже.",
        "ai_error":               "Произошла ошибка. Попробуй ещё раз.",
        "help_text":              (
            "❓ Помощь\n\n"
            "Мы бы помогли, но рынок сам не знает, что делает.\n\n"
            "Попробуй кнопки:\n"
            "💰 Крипта\n"
            "📈 Акции\n"
            "🔥 Top Ideas\n"
            "📰 Новости"
        ),
    },
    LANG_EN: {
        "choose_lang":            "Выберите язык / Choose language:",
        "lang_set":               "Language set: English 🇺🇸",
        "start":                  (
            "🚀 FinMarket Assistant\n\n"
            "Choose a section:\n"
            "💰 Crypto — coins, price and analysis\n"
            "📈 Stocks — tickers, price and analysis\n"
            "🔥 Top Ideas — best data-based ideas\n"
            "📰 News — market news\n"
            "🤖 AI Assistant — ask the market a question\n"
            "❓ Help — almost useless button\n\n"
            "⚠️ Not financial advice."
        ),
        "main_menu":              "🏠 Main Menu",
        "crypto_menu":            "💰 Crypto\n\nSelect a coin:",
        "price_label":            "Price",
        "change_label":           "24h Change",
        "trend_label":            "Trend",
        "risk_label":             "Risk",
        "comment_label":          "Comment",
        "crypto_error":           "Could not fetch coin data.",
        "price_usage":            "Select a coin from the list.",
        "stocks_menu":            "📈 Stocks\n\nSelect a stock:",
        "stock_change":           "Daily Change",
        "stock_error":            "Could not fetch stock data.",
        "analyze_no_coin":        "Select a coin first, then press Analyze Coin.",
        "analyze_stock_no_stock": "Select a stock first, then press Analyze Stock.",
        "analyze_header":         "📊 Analysis: {symbol}",
        "analyze_stock_header":   "📊 {symbol} — Analysis",
        "market_signal_label":    "Market signal",
        "verdict_label":          "Verdict",
        "positives_label":        "Positives",
        "risks_label":            "Risks",
        "negatives_label":        "Negatives",
        "conclusion_label":       "Conclusion",
        "analyze_error":          "Could not fetch data for analysis.",
        "daily_gain":             "Daily gain: +{change}%",
        "daily_loss":             "Daily loss: {change}%",
        "top_ideas_loading":      "⏳ Analyzing the market...",
        "top_ideas_no_data":      "No interesting ideas right now.",
        "top_ideas_header":       "🔥 Top Ideas\n",
        "top_ideas_disclaimer":   "Data-based screener. Not a prediction.\n⚠️ Not financial advice.",
        "top_ideas_reasons":      "Reasons",
        "top_ideas_error":        "Could not fetch data.",
        "news_loading":           "⏳ Loading news...",
        "news_source":            "Source",
        "news_impact":            "Impact",
        "news_why":               "Why it matters",
        "news_error":             "Could not load news. Try again later.",
        "ai_enter":               "🤖 AI Assistant\n\nAsk a finance question.\nPress ⬅️ Main Menu to exit.",
        "ai_thinking":            "⏳ Thinking...",
        "ai_not_finance":         "I only answer finance and market-related questions.",
        "ai_quota_exceeded":      "⚠️ Gemini quota is exhausted. Try again later.",
        "ai_timeout":             "⏳ Gemini is taking too long to answer. Try again a bit later.",
        "ai_error":               "An error occurred. Please try again.",
        "help_text":              (
            "❓ Help\n\n"
            "We would help, but the market does not know what it is doing either.\n\n"
            "Try the buttons:\n"
            "💰 Crypto\n"
            "📈 Stocks\n"
            "🔥 Top Ideas\n"
            "📰 News"
        ),
    },
}

_all_labels_cache: dict = {}


def all_labels(key: str) -> frozenset:
    if key not in _all_labels_cache:
        _all_labels_cache[key] = frozenset(LABELS[lang][key] for lang in LABELS)
    return _all_labels_cache[key]


def get_lang(user_id: int):
    return _user_lang.get(user_id)


def set_lang(user_id: int, lang: str):
    _user_lang[user_id] = lang


def user_lang(user_id: int) -> str:
    return _user_lang.get(user_id, LANG_RU)


def t(user_id: int, key: str) -> str:
    lang = _user_lang.get(user_id, LANG_RU)
    return STRINGS[lang].get(key, STRINGS[LANG_RU].get(key, key))
