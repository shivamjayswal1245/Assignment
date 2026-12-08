import requests

# 1. Current Bitcoin price in INR and response status.
url="https://api.coingecko.com/api/v3/simple/price"
try:
    r=requests.get(url,params={"ids":"bitcoin","vs_currencies":"inr"},timeout=15)
    print("Status:",r.status_code); r.raise_for_status()
    print("Bitcoin INR:",r.json()["bitcoin"]["inr"])
except requests.RequestException as e: print("Request error:",e)

# 2. Ahmedabad weather. Get a free key from OpenWeatherMap.
KEY="YOUR_OPENWEATHERMAP_API_KEY"
weather_url="https://api.openweathermap.org/data/2.5/weather"
try:
    r=requests.get(weather_url,params={"q":"Ahmedabad","appid":KEY,"units":"metric"},timeout=15)
    r.raise_for_status(); print(r.json())
except requests.RequestException as e: print("Weather error. Check API key:",e)

# 3. Return temperature for a city.
def get_city_temperature(city):
    result=requests.get(weather_url,params={"q":city,"appid":KEY,"units":"metric"},timeout=15)
    result.raise_for_status()
    return result.json()["main"]["temp"]
# Example: print(get_city_temperature("Ahmedabad"))

# 4. Send name and favourite app to httpbin.
try:
    r=requests.post("https://httpbin.org/post",
                    json={"name":"Shivam Jayswal","favorite_app":"Spotify"},timeout=15)
    print(r.status_code,r.json())
except requests.RequestException as e: print(e)

# 5. Fix Dogecoin code by calling .json() before accessing keys.
try:
    r=requests.get(url,params={"ids":"dogecoin","vs_currencies":"inr"},timeout=15)
    r.raise_for_status()
    data=r.json()
    print("Dogecoin INR:",data["dogecoin"]["inr"])
except (requests.RequestException,KeyError) as e: print(e)
