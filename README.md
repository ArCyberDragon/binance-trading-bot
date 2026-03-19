# 🤖 Binance Futures Trading Bot

A clean, modular CLI tool for placing and managing **Binance Futures Testnet** orders via the official Binance API.

> ⚠️ **Testnet only.** No real funds are used. Safe to experiment with.

---

## 📁 Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py          # Package marker
│   ├── client.py            # Binance client initialization
│   ├── orders.py            # Order placement, cancellation, position fetch
│   ├── validators.py        # Input validation logic
│   └── logging_config.py    # Rotating file + console logger
│
├── cli.py                   # Main entry point (sub-command CLI)
├── requirements.txt         # Python dependencies
├── .env.example             # API key template
└── README.md
```

---

## ⚙️ Setup

### 1. Clone & install dependencies

```bash
git clone https://github.com/your-username/trading_bot.git
cd trading_bot
pip install -r requirements.txt
```

### 2. Configure API credentials

```bash
cp .env .env
```

Edit `.env` and paste your **Binance Futures Testnet** keys:

```env
API_KEY=your_testnet_api_key_here
API_SECRET=your_testnet_api_secret_here
```

> Get free testnet keys at: **https://testnet.binancefuture.com**

---

## 🚀 Usage

### Place a Market Order

```bash
python cli.py place --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a Limit Order

```bash
python cli.py place --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

### View Open Orders

```bash
python cli.py orders --symbol BTCUSDT
```

### View Current Position

```bash
python cli.py position --symbol BTCUSDT
```

### Cancel an Order

```bash
python cli.py cancel --symbol BTCUSDT --order-id 123456789
```

---

## 🧠 Module Breakdown

| File | Responsibility |
|---|---|
| `bot/client.py` | Initializes Binance client with testnet URL |
| `bot/orders.py` | `place_order`, `cancel_order`, `get_open_orders`, `get_position` |
| `bot/validators.py` | Validates symbol, side, order type, quantity, and price |
| `bot/logging_config.py` | Rotating log file (`bot.log`) + console warnings |
| `cli.py` | Parses sub-commands and routes to the correct handler |

---

## 📝 Logging

All activity is logged to **`bot.log`** automatically.

- Max file size: **5 MB** (then rotates, keeps 3 backups)
- Format: `YYYY-MM-DD HH:MM:SS  [LEVEL]   Message`
- Only `WARNING` and above appear in the terminal; `INFO` goes to file only

---

## ✅ Input Validation

The validator catches errors **before** hitting the API:

| Rule | Behaviour |
|---|---|
| `side` not BUY/SELL | Raises `ValueError` |
| `type` not MARKET/LIMIT | Raises `ValueError` |
| `quantity <= 0` | Raises `ValueError` |
| LIMIT order with no price | Raises `ValueError` |
| price `<= 0` | Raises `ValueError` |

---

## 🔒 Security Notes

- Never commit your `.env` file — it's in `.gitignore`
- Keys only have testnet scope — zero real-money risk
- All secrets are read from environment variables, never hardcoded

---

## 📦 Dependencies

| Package | Version | Purpose |
|---|---|---|
| `python-binance` | 1.0.19 | Binance REST API wrapper |
| `python-dotenv` | 1.0.1 | Load `.env` file into environment |

---

## 🗺️ Roadmap

- [ ] Stop-loss / take-profit orders
- [ ] WebSocket price streaming
- [ ] Strategy backtesting mode
- [ ] Telegram / Discord notifications

---

## 📄 License

MIT — free to use, modify, and distribute.
