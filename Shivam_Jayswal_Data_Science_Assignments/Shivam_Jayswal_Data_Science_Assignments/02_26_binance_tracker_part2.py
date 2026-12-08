import requests, time

# 1. Fetch 24-hour data for ten coins.
SYMBOLS=["BTCUSDT","ETHUSDT","BNBUSDT","SOLUSDT","XRPUSDT",
         "ADAUSDT","DOGEUSDT","TRXUSDT","AVAXUSDT","LINKUSDT"]
def get_market_data():
    r=requests.get("https://api.binance.com/api/v3/ticker/24hr",timeout=20)
    r.raise_for_status()
    return [coin for coin in r.json() if coin["symbol"] in SYMBOLS]

try:
    market=get_market_data()
    for coin in market: print(coin["symbol"],coin["lastPrice"])
except requests.RequestException as error:
    print("Network/API problem:",error); market=[]

# 2. Return coin with the greatest absolute percentage movement.
def findMostVolatileCoin(data):
    return max(data,key=lambda x:abs(float(x["priceChangePercent"]))) if data else None
volatile=findMostVolatileCoin(market)
if volatile: print("Most volatile:",volatile["symbol"],volatile["priceChangePercent"],"%")

# 3. Return coins priced below the average price in USDT.
def getCoinsBelowAverage(data):
    if not data: return []
    average=sum(float(x["lastPrice"]) for x in data)/len(data)
    return [x for x in data if float(x["lastPrice"])<average]
for coin in getCoinsBelowAverage(market): print("Below average:",coin["symbol"])

# 4. Calculate total quote volume and rank by individual volume.
total_volume=sum(float(x["quoteVolume"]) for x in market)
print("Total traded volume USDT:",round(total_volume,2))
for rank,coin in enumerate(sorted(market,key=lambda x:float(x["quoteVolume"]),reverse=True),1):
    print(rank,coin["symbol"],coin["quoteVolume"])

# 5. Optional hourly schedule. Ctrl+C stops it; retry after network errors.
def run_hourly_tracker():
    while True:
        try: print("Updated coin count:",len(get_market_data()))
        except requests.RequestException as error:
            print("Temporary issue:",error,"Retrying in one minute.")
            time.sleep(60); continue
        time.sleep(3600)
# Uncomment to start the hourly tracker: run_hourly_tracker()
