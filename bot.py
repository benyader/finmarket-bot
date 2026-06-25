import asyncio
from aiogram import Bot, Dispatcher

from config import BOT_TOKEN
from handlers import common, crypto, stocks, language, ai

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

dp.include_router(language.router)
dp.include_router(ai.router)
dp.include_router(common.router)
dp.include_router(crypto.router)
dp.include_router(stocks.router)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
