# Binance Futures Testnet Trading Bot (Python CLI)

## Overview

This project is a command-line based trading bot built in Python that interacts with the Binance Futures Testnet (USDT-M). It allows users to place MARKET and LIMIT orders using a clean and modular code structure.

The project demonstrates API integration, validation, logging, and error handling.

---

## Features

* Place MARKET and LIMIT orders
* Supports BUY and SELL
* CLI-based input using argparse
* Modular structure (client, orders, validation, logging)
* Logs requests, responses, and errors
* Handles invalid inputs and API failures
* Uses Binance Futures Testnet (no real money)

---

## Tech Stack

* Python 3.x
* python-binance
* argparse
* python-dotenv
* logging

---

## Project Structure

trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example

---

## Setup Instructions

1. Clone repository
   git clone https://github.com/Sankeertanaaa/binance-bot.git

2. Install dependencies
   pip install -r requirements.txt

3. Create `.env` file
   API_KEY=your_testnet_api_key
   API_SECRET=your_testnet_secret_key

---

## Usage

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000

---

## Sample Output

Order Summary:
Symbol: BTCUSDT
Side: BUY
Type: MARKET
Quantity: 0.001

Order placed successfully (status: FILLED)
Order ID: 12345678

---

## Logging

Logs are stored in:
logs/app.log

---

## Notes

* Uses Binance Futures Testnet
* No real money is involved
* Safe for testing

---

## Author

Sankeertana
