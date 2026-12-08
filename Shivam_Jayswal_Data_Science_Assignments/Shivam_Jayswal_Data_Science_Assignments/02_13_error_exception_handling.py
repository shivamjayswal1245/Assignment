# 1. Divide songs equally among playlists.
def safe_playlist_divide(total_songs,num_playlists):
    try: return total_songs/num_playlists
    except ZeroDivisionError:
        print("Cannot divide by zero playlists!")
print(safe_playlist_divide(40,4)); safe_playlist_divide(20,0)

# 2. Safely split a restaurant bill.
try:
    bill=float(input("Enter bill amount: "))
    friends=int(input("Enter number of friends: "))
    if friends<=0: print("Friends must be greater than zero.")
    else: print("Each person pays:",round(bill/friends,2))
except ValueError: print("Invalid input. Enter numbers only.")
finally: print("Thank you for using Bill Splitter!")

# 3. Custom exception for an invalid discount.
class InvalidDiscountError(Exception): pass
def get_discounted_price(price,discount_percent):
    if not 0<=discount_percent<=100: raise InvalidDiscountError("Discount must be between 0 and 100%.")
    return price-price*discount_percent/100
try: print(get_discounted_price(1200,15)); print(get_discounted_price(1200,130))
except InvalidDiscountError as error: print(error)

# 4. Catch non-integer follower input.
try:
    followers=int(input("Enter Instagram followers: "))
    print("You have",followers,"followers")
except ValueError: print("Invalid input!")
