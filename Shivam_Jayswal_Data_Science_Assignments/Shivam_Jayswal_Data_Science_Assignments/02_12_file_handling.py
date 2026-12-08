import csv, json
from pathlib import Path

# 1. Write five favourite songs, one per line.
songs = ["Kesariya", "Heeriye", "Ilahi", "Chaleya", "O Maahi"]
with open("my_fav_songs.txt","w",encoding="utf-8") as f:
    f.write("\n".join(songs))

# 2. Read song names in uppercase.
with open("my_fav_songs.txt","r",encoding="utf-8") as f:
    for song in f:
        print(song.strip().upper())

# 3. Create a sample cricket CSV and calculate strike rate.
rows=[["Player","Runs","Balls"],["Ruturaj Gaikwad",42,28],["Rinku Singh",31,16],
      ["Suryakumar Yadav",56,32],["Jadeja",24,18],["Bumrah",8,5]]
with open("ipl_scores.csv","w",newline="",encoding="utf-8") as f: csv.writer(f).writerows(rows)
with open("ipl_scores.csv",newline="",encoding="utf-8") as f:
    for row in list(csv.DictReader(f)):
        print(row["Player"],round(int(row["Runs"])/int(row["Balls"])*100,2))

# 4. Read restaurant JSON and print ratings above 4.
restaurants=[{"name":"Green Bowl","cuisine":"Indian","rating":4.4},
             {"name":"Pasta Corner","cuisine":"Italian","rating":3.9}]
with open("zomato_restaurants.json","w",encoding="utf-8") as f: json.dump(restaurants,f,indent=4)
with open("zomato_restaurants.json",encoding="utf-8") as f:
    for place in json.load(f):
        if place["rating"]>4: print(place["name"])

# 5. Check file and print absolute path.
song_file=Path("my_fav_songs.txt")
print(song_file.resolve() if song_file.exists() else "File not found")
