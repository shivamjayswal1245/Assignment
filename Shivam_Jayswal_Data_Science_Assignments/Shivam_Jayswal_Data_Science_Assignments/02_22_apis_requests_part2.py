import requests, csv, json

# 1. POST name and favourite app as JSON.
try:
    r=requests.post("https://httpbin.org/post",
                    json={"name":"Shivam Jayswal","favorite_app":"Spotify"},timeout=15)
    r.raise_for_status(); print(r.json())
except requests.RequestException as e: print(e)

# 2. Get five public repositories of GitHub user octocat.
try:
    r=requests.get("https://api.github.com/users/octocat/repos",
                   params={"per_page":5},timeout=15)
    r.raise_for_status()
    for repo in r.json(): print(repo["name"],repo["created_at"])
except requests.RequestException as e: print(e)

# 3. POST a sample post and print returned ID.
try:
    r=requests.post("https://jsonplaceholder.typicode.com/posts",
        json={"title":"Learning APIs","body":"Python practice","userId":7},timeout=15)
    r.raise_for_status(); print("Post ID:",r.json().get("id"))
except requests.RequestException as e: print(e)

# 4. Save ten random users to CSV.
try:
    r=requests.get("https://randomuser.me/api/",params={"results":10},timeout=15)
    r.raise_for_status()
    with open("random_users.csv","w",newline="",encoding="utf-8") as f:
        writer=csv.writer(f); writer.writerow(["Name","Email"])
        for person in r.json()["results"]:
            full_name=person["name"]["first"]+" "+person["name"]["last"]
            writer.writerow([full_name,person["email"]])
    print("Saved random_users.csv")
except requests.RequestException as e: print(e)

# 5. Save title and release date for five trending movies. Add your TMDB key.
try:
    r=requests.get("https://api.themoviedb.org/3/trending/movie/day",
                   params={"api_key":"YOUR_TMDB_API_KEY"},timeout=15)
    r.raise_for_status()
    movies=[{"title":m.get("title"),"release_date":m.get("release_date")}
            for m in r.json().get("results",[])[:5]]
    with open("trending_movies.json","w",encoding="utf-8") as f: json.dump(movies,f,indent=4)
    print("Saved trending_movies.json")
except requests.RequestException as e: print("TMDB error:",e)
