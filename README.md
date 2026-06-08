# Binance Futures Testnet Trading Bot

A Python CLI tool to place **Market** and **Limit** orders on the Binance Futures Testnet (USDT-M).

## Setup

### 1. Clone & Install

```bash
git clone <your-repo-url>
cd trading_bot
pip install -r requirements.txt
```

### 2. Configure API Keys

1. Log in to [Binance](https://www.binance.com) and go to [Demo Trading API Management](https://demo.binance.com/en/my/settings/api-management).
2. Create a new API key and enable **Futures** permission.
3. Copy the example env file and fill in your credentials:

```bash
cp .env.example .env
```

Edit `.env`:
```
BINANCE_TESTNET_API_KEY=your_actual_key
BINANCE_TESTNET_API_SECRET=your_actual_secret
```

## Usage

### Place a Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.01
```

### Place a Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.01 --price 120000
```

### View Help

```bash
python cli.py --help
```

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py          # Binance client wrapper
    orders.py          # Order placement logic
    validators.py      # Input validation
    logging_config.py  # Logging setup
  cli.py               # CLI entry point
  .env.example         # API key template
  requirements.txt
  README.md
```

## Logging

All API requests, responses, and errors are logged to `trading_bot.log`. The console only shows warnings and errors to keep terminal output clean.

## Assumptions

- Targets the **Binance Demo Trading** environment (`demo-fapi.binance.com`) for USDT-M Futures.
- The `python-binance` library handles request signing. The futures base URL is overridden to point to the demo endpoint.
- `LIMIT` orders default to `GTC` (Good Till Cancelled) time-in-force.
- Symbol validation is basic — the Binance API rejects invalid pairs with a descriptive error.
