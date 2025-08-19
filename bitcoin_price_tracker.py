import requests
import argparse
import time
import sys

def fetch_bitcoin_price(exchange, exchange_rate):
    url = f'https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd&include_market_cap=false&include_24hr_vol=false&include_24hr_change=false&include_last_updated_at=false'
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        usd_price = data['bitcoin']['usd']
        gbp_price = usd_price * exchange_rate
        return usd_price, gbp_price
    else:
        print(f"Failed to fetch data from {exchange}. Error: {response.status_code}")
        sys.exit(1)

def track_bitcoin_price(exchange, exchange_rate, interval):
    print(f"Tracking Bitcoin price from {exchange} every {interval} seconds...\n")
    try:
        while True:
            usd_price, gbp_price = fetch_bitcoin_price(exchange, exchange_rate)
            print(f"Bitcoin Price ({exchange}): ${usd_price:.2f} (£{gbp_price:.2f})")
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\nTracking stopped by user.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Bitcoin Price Tracker')
    parser.add_argument('exchange', type=str, help='Cryptocurrency exchange to track Bitcoin price from (e.g., coingecko)')
    parser.add_argument('exchange_rate', type=float, help='Exchange rate to convert USD to GBP')
    parser.add_argument('--interval', type=int, default=60, help='Interval in seconds to fetch Bitcoin price (default: 60)')
    args = parser.parse_args()

    track_bitcoin_price(args.exchange, args.exchange_rate, args.interval)

#Enter - python bitcoin_price_tracker.py coingecko 0.79 --interval 60
#This will start the code after running the file in the python terminal