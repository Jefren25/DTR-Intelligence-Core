# DTR Intelligence Core

Starter Telegram bot for manually recording Dragon/Tiger/Tie outcomes and viewing descriptive statistics.

## Commands
- `/start` — help
- `/add D` — record Dragon
- `/add T` — record Tiger
- `/add X` — record Tie
- `/stats` — observed frequencies and transitions
- `/history` — recent outcomes
- `/clear` — clear in-memory session history

## Run locally
1. Install Python 3.10 or newer.
2. Run `pip install -r requirements.txt`.
3. Set `TELEGRAM_BOT_TOKEN` as an environment variable.
4. Run `python main.py`.

## Railway
Deploy this repository and add `TELEGRAM_BOT_TOKEN` under the service Variables. Never commit your real token.

## Important limitations
This starter stores history in memory, so it resets when the service restarts. It does not connect to CasinoPlus or any live feed. A live integration requires an authorized provider and its API documentation. Statistics describe past records and cannot guarantee or reliably predict the next result.
