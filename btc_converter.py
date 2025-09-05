import requests
import os

def clear_screen():
    """Clear the terminal screen (Linux and macOS)."""
    os.system("clear")

def get_btc_price(currency="usd"):
    """Fetch the real-time Bitcoin price for the chosen currency."""
    url = f"https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies={currency}"
    response = requests.get(url)
    data = response.json()
    return data["bitcoin"][currency]

def fiat_to_sats(amount, currency="usd"):
    """Convert fiat (USD/BRL/etc.) amount to satoshis."""
    btc_price = get_btc_price(currency)
    btc_amount = amount / btc_price
    sats = btc_amount * 100_000_000
    return sats

def sats_to_currency(sats, currency="usd"):
    """Convert satoshis to fiat (USD/BRL/etc.)."""
    btc_price = get_btc_price(currency)
    btc_amount = sats / 100_000_000
    return btc_amount * btc_price

if __name__ == "__main__":
    while True:
        clear_screen()
        print("=== BTC Converter ===")
        print("ℹ️  1 BTC = 100,000,000 sats\n")
        print("1 - Convert fiat → sats")
        print("2 - Convert sats → fiat")
        print("0 - Exit")
        option = input("\nChoose an option (0, 1 or 2): ").strip()

        if option == "0":
            clear_screen()
            print("Exiting... see you next time! 👋")
            break

        currency = input("Enter the currency (usd/brl): ").strip().lower()

        if option == "1":
            amount = float(input(f"Enter the amount in {currency.upper()}: "))
            sats = fiat_to_sats(amount, currency)
            clear_screen()
            print(f"{amount} {currency.upper()} equals {int(sats):,} sats")
        elif option == "2":
            sats = int(input("Enter the amount in sats: "))
            fiat = sats_to_currency(sats, currency)
            clear_screen()
            print(f"{sats:,} sats equals {fiat:,.2f} {currency.upper()}")
        else:
            clear_screen()
            print("⚠️ Invalid option.")

        input("\nPress ENTER to continue...")

