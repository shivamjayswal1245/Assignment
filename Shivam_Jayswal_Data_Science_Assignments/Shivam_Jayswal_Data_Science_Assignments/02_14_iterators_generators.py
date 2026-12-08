# 1. Manually read songs using iter() and next().
tracks=["Raataan Lambiyan","Maan Meri Jaan","O Maahi","Zinda","Safarnama"]
track_iter=iter(tracks)
for _ in range(len(tracks)): print(next(track_iter))

# 2. Show food order position starting from 1.
order=["Paneer Tikka","Masala Dosa","Veg Biryani","Cold Coffee"]
for number,item in enumerate(order,start=1): print(number,item)

# 3. Match cricket teams and scores.
teams=["Chennai Super Kings","Mumbai Indians","Rajasthan Royals"]
scores=[185,172,196]
for team,score in zip(teams,scores): print(f"{team}: {score}")

# 4. Generator returns one video title each time.
def playlist_generator(titles):
    for title in titles: yield title
video_iter=playlist_generator(["Python Basics","Loops in Python","Python Lists"])
print(next(video_iter)); print(next(video_iter)); print(next(video_iter))

# 5. Generate coupons SAVE10 through SAVE50.
def discount_coupon_generator():
    for value in range(10,51,10): yield f"SAVE{value}"
for coupon in discount_coupon_generator(): print(coupon)
