---

#  Binance Futures Testnet Trading Bot

## Developed By

Vyshnavi Kakarla

---

## Overview

This project is a Python-based Binance Futures Trading Bot built to interact with the Binance Futures Testnet API.

It demonstrates:

* Secure API key management
* Futures order execution
* Structured logging
* Input validation
* Clean CLI-based interface
* Robust API error handling

---

## Features

*  MARKET Orders
*  LIMIT Orders
*  STOP_MARKET Orders (Bonus)
*  Optional Leverage Configuration
*  Input Validation
*  Structured Logging System
*  Clean Command-Line Interface (CLI)
*  Exception Handling for API Errors

---

##  Setup Instructions

###  Clone the Repository

```
git clone <your-repo-url>
cd Trading_bot
```

###  Create a `.env` File

Add your Binance Testnet API credentials:

```
BINANCE_API_KEY=testnet_api_key
BINANCE_API_SECRET=testnet_secret_key
```

#Make sure these keys are generated from Binance Testnet (not production).

###  Install Dependencies

```
pip install -r requirements.txt
```

---

## Run Examples

### MARKET Order

```
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order

```
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

### STOP_MARKET Order

```
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --price 58000
```

---

##  Logging

All API requests, responses, and errors are recorded in:

```
trading_bot.log
```

Each log entry includes:

* Timestamp
* Log Level (INFO / ERROR)
* Order parameters
* API response or failure reason

Example:

```
INFO - Order Request -> Symbol: BTCUSDT, Side: BUY, Type: MARKET
ERROR - APIError(code=-2015): Invalid API-key, IP, or permissions
```

---

## Futures Testnet API Error Note

During testing, the following error was encountered:

```
APIError(code=-2015): Invalid API-key, IP, or permissions
```

This error typically occurs when:

* Testnet API keys are invalid
* API permissions are not enabled
* IP restrictions are applied
* Futures Testnet access is regionally restricted

The bot is designed to handle such API failures gracefully and log them without crashing.

---

## Design Highlights

* Modular architecture
* Secure environment variable usage
* Clean separation of business logic
* Production-style logging
* Robust error handling

---

## Conclusion

This Trading Bot demonstrates practical Binance API integration, futures order execution, structured logging, and resilient error handling in a clean and scalable architecture.

The system is easily extendable for strategy-based automation and advanced trading logic.

