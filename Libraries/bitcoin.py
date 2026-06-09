import sys
import requests

url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
js = requests.get(url).json()
price = float(js["price"])

if len(sys.argv) != 2:
        sys.exit("Missing command-line argument  ")
try:
    usd = float(sys.argv[1]) * price
    print(f"${usd:,.2f}")       
except requests.RequestException:
    ...
except ValueError:
      sys.exit("Command-line argument is not a number")
      

