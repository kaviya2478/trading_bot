# Binance Futures Testnet Trading Bot

## Features

* Place MARKET orders
* Place LIMIT orders
* Supports BUY and SELL
* CLI input using argparse
* Logging to file
* Error handling
* Input validation

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
├── .env
├── cli.py
├── README.md
└── requirements.txt
```

---

## Installation

Create virtual environment:

```bash
python -m venv .venv
```

Activate:

Windows:

```bash
.\.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file:

```env
API_KEY=your_testnet_api_key
API_SECRET=your_testnet_api_secret
```

---

## Usage

### MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 150000
```

---

## Assumptions

* Uses Binance Futures Testnet (USDT-M).
* Requires valid Testnet API credentials.
* LIMIT orders use GTC (Good Till Cancelled).
