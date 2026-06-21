from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards import main_keyboard
from services.top_ideas_service import get_top_ideas
from services.news_service import get_crypto_news

router = Router()


@router.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer(
        "🚀 FinMarket Assistant\n\n"
        "Что хочешь проверить?\n\n"
        "💰 Крипта — BTC, ETH, SOL\n"
        "📈 Акции — NVDA, AAPL, TSLA, MSFT\n"
        "📰 Новости — скоро добавим\n"
        "🌍 Рынок сейчас — скоро добавим\n\n"
        "Пример команды:\n"
        "/price BTC",
        reply_markup=main_keyboard
    )


@router.message(lambda message: message.text == "⬅️ Главное меню")
async def back_to_main(message: Message):
    await message.answer(
        "🏠 Главное меню",
        reply_markup=main_keyboard
    )


@router.message(lambda message: message.text == "🔥 Top Ideas")
async def top_ideas_handler(message: Message):
    await message.answer("⏳ Анализирую рынок...")
    try:
        ideas = await get_top_ideas()
        if not ideas:
            await message.answer("Нет интересных идей прямо сейчас.")
            return

        lines = ["🔥 Top Ideas\n"]
        for i, idea in enumerate(ideas, 1):
            reasons = "\n".join(f"- {r}" for r in idea["reasons"])
            lines.append(f"{i}. {idea['symbol']} ({idea['name']})\n\nПричины:\n{reasons}")

        await message.answer("\n\n".join(lines) + "\n\nNot financial advice.")
    except Exception:
        await message.answer("Не смог получить данные.")


@router.message(lambda message: message.text == "📰 Новости")
async def news_menu(message: Message):
    await message.answer("⏳ Загружаю новости...")
    try:
        news = await get_crypto_news()
        lines = ["📰 Crypto News\n"]
        for i, item in enumerate(news, 1):
            lines.append(
                f"{i}. {item['title']}\n"
                f"Source: {item['source']}\n"
                f"Impact: {item['impact']}\n"
                f"Why it matters: {item['why']}"
            )
        await message.answer("\n\n".join(lines))
    except Exception:
        await message.answer("Не смог загрузить новости. Попробуй позже.")


@router.message(lambda message: message.text == "🌍 Рынок сейчас")
async def market_menu(message: Message):
    await message.answer(
        "🌍 Рынок сейчас скоро добавим.\n\n"
        "Будет обзор крипты, фондового рынка и важных новостей."
    )


@router.message(lambda message: message.text == "❓ Помощь")
async def help_menu(message: Message):
    await message.answer(
        "Команды:\n\n"
        "/start — главное меню\n"
        "/price BTC — цена крипты\n\n"
        "Дальше добавим акции, новости и AI-анализ."
    )
