import requests, asyncio

# 1. Use a Session to fetch TMDB trending movies.
with requests.Session() as session:
    try:
        r=session.get("https://api.themoviedb.org/3/trending/movie/day",
                      params={"api_key":"YOUR_TMDB_API_KEY"},timeout=15)
        r.raise_for_status(); print(r.json())
    except requests.RequestException as e: print("TMDB error:",e)

# 2. API key authentication example:
# response=session.get(api_url,params={"api_key":"YOUR_PRIVATE_KEY"})
# Keep private keys secret; do not upload them publicly.

# 3. Login session flow example. These paths are placeholders because the task
# does not name a real Zomato API endpoint.
# with requests.Session() as food_session:
#   login=food_session.post("https://your-api.example/login",
#       json={"username":"demo","password":"demo"})
#   token=login.json()["token"]
#   food_session.headers.update({"Authorization":f"Bearer {token}"})
#   orders=food_session.get("https://your-api.example/orders")
#   print(orders.json())

# 4. Async request for latest five JSONPlaceholder posts.
async def fetch_latest_posts():
    import aiohttp
    async with aiohttp.ClientSession() as client:
        async with client.get("https://jsonplaceholder.typicode.com/posts",
                              params={"_limit":5}) as response:
            response.raise_for_status()
            for post in await response.json(): print(post["id"],post["title"])
if __name__=="__main__":
    asyncio.run(fetch_latest_posts())

# 5. OAuth 2.0 main steps:
# Register app -> redirect user to authorization page -> receive authorization code
# -> exchange code for access token -> send token in Authorization: Bearer header.
