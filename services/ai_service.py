import asyncio
import os
import traceback

import google.generativeai as genai
from google.api_core import exceptions as google_exceptions

DEFAULT_GEMINI_MODEL = "gemini-2.5-flash-lite"
FALLBACK_GEMINI_MODELS = ("gemini-flash-latest", "gemini-2.5-flash")
SKIP_MODEL_PARTS = ("image", "tts", "live", "embedding", "veo", "imagen")
GEMINI_TIMEOUT_SECONDS = 25

_SYSTEM = """You are a finance AI assistant for a Telegram bot called FinMarket Assistant.

STRICT RULES:
1. Answer ONLY questions about: finance, investing, stocks, crypto, markets, economics, trading, monetary policy.
2. If the question is NOT related to these topics, respond with exactly one word: NOT_FINANCE
3. Never give direct "buy now" or "sell now" commands.
4. Never guarantee profit.
5. Always mention relevant risks.
6. Use cautious, measured language.
7. Keep response under 1100 characters.
8. Respond in {lang}."""


def _is_quota_error(error: Exception) -> bool:
    error_text = str(error).lower()
    return (
        isinstance(error, google_exceptions.ResourceExhausted)
        or "429" in error_text
        or "quota" in error_text
        or "resourceexhausted" in error_text
        or "resource exhausted" in error_text
    )


async def ask_gemini(question: str, context: str, lang: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[GEMINI ERROR] GEMINI_API_KEY is missing. Add it to your .env file.")
        return "AI_ERROR"

    lang_label = "Russian" if lang == "ru" else "English"
    system = _SYSTEM.format(lang=lang_label)

    context_block = ""
    if context:
        header = "Текущие рыночные данные:" if lang == "ru" else "Current market data:"
        context_block = f"{header}\n{context}\n\n"

    user_label = "Вопрос:" if lang == "ru" else "Question:"
    full_prompt = f"{system}\n\n{context_block}{user_label} {question}"

    def _call():
        genai.configure(api_key=api_key)
        configured_model = os.getenv("GEMINI_MODEL", DEFAULT_GEMINI_MODEL)
        models = list(dict.fromkeys((configured_model, *FALLBACK_GEMINI_MODELS)))
        last_error = None

        try:
            for model_info in genai.list_models():
                model_name = model_info.name
                lower_name = model_name.lower()
                methods = getattr(model_info, "supported_generation_methods", [])
                if "generateContent" not in methods:
                    continue
                if "flash" not in lower_name:
                    continue
                if any(part in lower_name for part in SKIP_MODEL_PARTS):
                    continue
                models.append(model_name)
        except Exception as e:
            if _is_quota_error(e):
                raise
            print(f"[GEMINI ERROR] Could not list models: {e}")

        for model_name in dict.fromkeys(models):
            try:
                model = genai.GenerativeModel(model_name)
                response = model.generate_content(
                    full_prompt,
                    generation_config={
                        "max_output_tokens": 500,
                        "temperature": 0.4,
                    },
                )
                return response.text if response else ""
            except Exception as e:
                if _is_quota_error(e):
                    raise
                last_error = e
                error_text = str(e).lower()
                if "not found" in error_text or "not supported" in error_text:
                    print(f"[GEMINI ERROR] Model {model_name} is unavailable, trying next model.")
                    continue
                raise

        raise last_error or RuntimeError("No Gemini model returned a response.")

    try:
        result = await asyncio.wait_for(
            asyncio.to_thread(_call),
            timeout=GEMINI_TIMEOUT_SECONDS,
        )
        if not result:
            return "AI_ERROR"
        if "NOT_FINANCE" in result.upper()[:60]:
            return "NOT_FINANCE"

        disclaimer = "\n\n⚠️ Не финансовый совет." if lang == "ru" else "\n\n⚠️ Not financial advice."
        truncated = result[:1100]
        if disclaimer.strip() not in truncated:
            truncated += disclaimer
        return truncated
    except asyncio.TimeoutError:
        print(f"[GEMINI ERROR] Request timed out after {GEMINI_TIMEOUT_SECONDS} seconds.")
        return "AI_TIMEOUT"
    except Exception as e:
        if _is_quota_error(e):
            print(f"[GEMINI ERROR] Gemini quota exceeded: {e}")
            return "AI_QUOTA_EXCEEDED"
        print(f"[GEMINI ERROR] {e}")
        traceback.print_exc()
        return "AI_ERROR"
