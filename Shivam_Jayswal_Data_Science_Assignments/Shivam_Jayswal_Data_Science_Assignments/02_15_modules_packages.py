import math, statistics, os
from datetime import date

# 1. Mean, median and square root of highest cricket score.
runs=[34,56,12,78,45,90]
print("Mean:",statistics.mean(runs))
print("Median:",statistics.median(runs))
print("Square root of highest:",math.sqrt(max(runs)))

# 2. Save this function in playlist_utils.py:
# def get_total_duration(songs):
#     return sum(songs)/60
# In main.py use:
# from playlist_utils import get_total_duration
# print(get_total_duration([185,210,195,240]))

# 3. Create today's dated folder inside MyNotes.
today=date.today().strftime("%Y-%m-%d")
os.makedirs(os.path.join("MyNotes",today),exist_ok=True)
print("Created folder:",today)

# 4. Fetch first 3 trending movies. Install requests and add your TMDB key.
import requests
try:
    r=requests.get("https://api.themoviedb.org/3/trending/movie/day",
                   params={"api_key":"YOUR_TMDB_API_KEY"},timeout=15)
    r.raise_for_status()
    for movie in r.json().get("results",[])[:3]: print(movie.get("title"))
except requests.RequestException as error: print("API error:",error)

# 5. Virtual environment commands (run in terminal):
# py -m venv insta_caption_generator
# insta_caption_generator\Scripts\activate
# python -m pip install numpy
# python -m pip list
