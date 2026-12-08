import requests, csv

# Binance prices are quoted in USDT. This example converts them to INR.
symbols=["BTCUSDT","ETHUSDT","BNBUSDT","SOLUSDT","XRPUSDT",
         "ADAUSDT","DOGEUSDT","TRXUSDT","AVAXUSDT","LINKUSDT"]

# 1. Fetch 24-hour ticker data for selected popular coins.
def fetch_coin_data():
    r=requests.get("https://api.binance.com/api/v3/ticker/24hr",timeout=20)
    r.raise_for_status()
    return [x for x in r.json() if x["symbol"] in symbols]

def get_usdt_inr():
    r=requests.get("https://api.coingecko.com/api/v3/simple/price",
                   params={"ids":"tether","vs_currencies":"inr"},timeout=15)
    r.raise_for_status(); return r.json()["tether"]["inr"]

try:
    coins=fetch_coin_data(); rate=get_usdt_inr()
    # 1. Print current price in INR.
    for coin in coins: print(coin["symbol"],round(float(coin["lastPrice"])*rate,2))
    # 2. Print 24-hour percentage change.
    for coin in coins: print(coin["symbol"],coin["priceChangePercent"],"%")
    # 3. Save price, high, low and change to CSV.
    with open("crypto_prices.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f); writer.writerow(["Name","Current INR","24h High INR","24h Low INR","24h Change %"])
        for coin in coins:
            writer.writerow([coin["symbol"],round(float(coin["lastPrice"])*rate,2),
                round(float(coin["highPrice"])*rate,2),round(float(coin["lowPrice"])*rate,2),
                coin["priceChangePercent"]])
    # 4. Highlight coins up by more than 5%.
    for coin in coins:
        if float(coin["priceChangePercent"])>5: print("UP MORE THAN 5%:",coin["symbol"])
except requests.RequestException as error: print("Market API error:",error)

# 5. Code is organized into fetch_coin_data(), get_usdt_inr(), and CSV writing.
