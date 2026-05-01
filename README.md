# Binance Futures Testnet Trading Bot (Python CLI)

## Overview

This project is a command-line based trading bot built in Python that interacts with the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders through a clean, modular, and reusable code structure.

The goal of this project is to demonstrate:

* API integration with a real-world trading platform
* Input validation and error handling
* Logging and debugging practices
* Clean backend-oriented project structure

---

## Features

* Place MARKET and LIMIT orders
* Supports both BUY and SELL sides
* CLI-based input using argparse
* Modular structure (client, orders, validation, logging)
* Logs API requests, responses, and errors
* Handles invalid input and API exceptions
* Uses Binance Futures Testnet (safe, no real money involved)

---

## Tech Stack

* Python 3.x
* python-binance (API SDK)
* argparse (CLI handling)
* python-dotenv (environment variables)
* logging (built-in Python module)

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py          # Binance client setup
│   ├── orders.py          # Order execution logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging configuration
│
├── logs/                  # Log files (ignored in git)
├── cli.py                 # CLI entry point
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
```

---

## Setup Instructions

### 1. Clone the repository

```
git clone <your-repo-link>
cd trading_bot
```

### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Create environment file

Create a `.env` file in the root directory and add:

```
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_secret_key
```

---

## Usage

### MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
```

---

## Sample Output

```
--- Order Summary ---
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order placed successfully (status: FILLED)
Order ID: 13097098736
Executed Qty: 0.001
Avg Price: 78223.9
```

---

## Logging

Logs are stored in:

```
logs/app.log
```

Each execution logs:

* Request details (symbol, side, type, quantity, price)
* API response
* Errors (if any)

---

## Assumptions

* Only Binance USDT-M Futures Testnet is supported
* Valid symbol (e.g., BTCUSDT) is provided by user
* Quantity and price are user-defined
* Testnet may have delayed execution due to low liquidity

---

## Safety Note

This project uses Binance Futures Testnet (Demo Trading environment).

* No real funds are used
* No real trades are executed
* Safe for testing and development

---

## Future Improvements

* Add Stop-Limit or OCO orders
* Add interactive CLI (menu-based interface)
* Add simple dashboard UI
* Add position tracking and PnL analysis

---

## Author
Sankeertana
