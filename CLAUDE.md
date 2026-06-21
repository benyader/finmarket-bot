# Project Rules

This is a Python Telegram bot project called finmarket-bot.

## Important rules

- Never open, modify, print, or expose `.env`.
- Never expose `BOT_TOKEN`.
- Do not delete working code without asking.
- Make small incremental changes.
- Explain what you want to change before editing files.
- Keep the code simple and beginner-friendly.
- Use aiogram v3 style.
- After changes, tell me which files were modified and how to test.

## Current project

- `bot.py` is the main Telegram bot file.
- `services/crypto_service.py` fetches crypto prices.
- `/start` and `/price BTC` already work.
- Crypto prices currently use CoinGecko.
- The project uses Python, aiogram, aiohttp, python-dotenv.

## Development plan

1. Clean up `bot.py`.
2. Add crypto buttons: BTC, ETH, SOL, BNB.
3. Add simple market analysis: trend, risk, comment.
4. Add stock support later.
5. Add news support later.
6. Add AI / Cloud API later.