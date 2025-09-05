# 🪙 BTC Converter

A simple **Python script** that converts between **fiat currencies (USD/BRL)** and **Bitcoin satoshis (sats)** directly in your **Linux terminal**.  
It uses the [CoinGecko API](https://www.coingecko.com/en/api) to fetch the real-time Bitcoin price.  

---

## 📌 Features
- Convert **fiat → sats**  
- Convert **sats → fiat**  
- Works with **USD** and **BRL** (easy to extend to other currencies)  
- Runs in the **terminal**, with a clean screen after each action  
- Always shows the base reference:  
  ```
  1 BTC = 100,000,000 sats
  ```

---

## 🚀 Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/btc_converter.git
   cd btc_converter
   ```

2. (Optional) Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install requests
   ```

4. Run the script:
   ```bash
   python btc_converter.py
   ```

---

## 🖥️ Example

```
=== BTC Converter ===
ℹ️  1 BTC = 100,000,000 sats

1 - Convert fiat → sats
2 - Convert sats → fiat
0 - Exit

Choose an option (0, 1 or 2): 1
Enter the currency (usd/brl): usd
Enter the amount in USD: 100
100 USD equals 15,750 sats
```

```
=== BTC Converter ===
ℹ️  1 BTC = 100,000,000 sats

1 - Convert fiat → sats
2 - Convert sats → fiat
0 - Exit

Choose an option (0, 1 or 2): 2
Enter the currency (usd/brl): brl
Enter the amount in sats: 50000
50,000 sats equals 210.50 BRL
```

---

## 🔮 Future Improvements
- Add support for more currencies (EUR, GBP, ARS, etc.)  
- Add **command-line arguments** (e.g., run directly: `python btc_converter.py 100 usd`)  
- Add price caching to reduce API calls  
- Unit tests with `pytest`  

---

## ⚖️ License
This project is licensed under the MIT License – feel free to use, modify, and share!  
