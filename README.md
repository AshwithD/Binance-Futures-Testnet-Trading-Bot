# Binance Futures Testnet Trading Bot (CLI)

A **Python CLI-based trading bot** for placing orders on **Binance USDT-M Futures Testnet**.
This project demonstrates API integration, input validation, logging, and error handling using a clean, reusable code structure.

---

## 📌 Features

* ✅ Connects to **Binance Futures Testnet**
* ✅ Supports **MARKET** and **LIMIT** orders
* ✅ Supports **BUY** and **SELL**
* ✅ CLI-based user input
* ✅ Input validation
* ✅ Structured logging to file
* ✅ Proper error handling
* ✅ Clean, modular codebase

---

## 🛠️ Tech Stack

* **Python 3.x**
* **python-binance**
* **python-dotenv**
* **argparse / sys (CLI)**

---

## 📂 Project Structure

```
Binance-Futures-Testnet-Trading-Bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance client (Testnet)
│   ├── orders.py          # Market & Limit order logic
│   ├── validators.py      # Input validation
│   ├── logging_config.py  # Logging configuration
│
├── cli.py                 # CLI entry point
├── requirements.txt
├── bot.log                # Generated log file
├── .env                   # API keys (ignored in git)
├── .gitignore
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/AshwithD/Binance-Futures-Testnet-Trading-Bot.git
```

---

### 5️⃣ Binance Futures Testnet Setup

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Create a Futures Testnet account
3. Generate API key
4. Enable **Futures permission**

---

## ▶️ How to Run

### 🔹 MARKET BUY order

```bash
python cli.py BTCUSDT BUY MARKET 0.003
```

---

### 🔹 MARKET SELL order

```bash
python cli.py BTCUSDT SELL MARKET 0.003
```

---

### 🔹 LIMIT SELL order

```bash
python cli.py BTCUSDT SELL LIMIT 0.003 80000
```

---

## 📤 Sample Output

```
✅ Order placed successfully
----------------------------------------
Order ID     : 12037069914
Symbol       : BTCUSDT
Status       : NEW
Executed Qty : 0.000
Avg Price    : 0.00
----------------------------------------
```

---

## 🧾 Logging

All actions are logged to `bot.log`, including:

* API connection
* Order placement
* Successful responses
* API errors and validation failures

Example:

```
2026-01-30 12:09:17 | INFO | Placing MARKET BUY order: BTCUSDT 0.003
```

---

## ❗ Error Handling Examples

* ❌ Invalid quantity
* ❌ Invalid order type
* ❌ API authentication errors
* ❌ Exchange trading rule violations (notional / price bands)

Errors are:

* Displayed clearly in CLI
* Logged in `bot.log`

---

## 📝 Assumptions

* This bot is for **educational and evaluation purposes only**
* Uses **Binance Futures Testnet**, not real funds
* No trading strategy implemented (API & system demo only)

---

## 🚀 Future Enhancements

* Stop-Limit orders
* TWAP strategy
* Fetch mark price dynamically
* Interactive CLI (menus)
* Web UI

---

## 👤 Author

**Ashwith D**
Python Developer 

---

## 📜 Disclaimer

This project is for **testing and learning purposes only**.
Do **NOT** use real API keys or trade on mainnet without proper risk management.

---
