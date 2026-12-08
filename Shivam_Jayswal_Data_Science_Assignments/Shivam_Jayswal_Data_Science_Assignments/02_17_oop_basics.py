# Tasks 1 and 2: Song class with preview method.
class Song:
    def __init__(self,title,artist,duration):
        self.title=title; self.artist=artist; self.duration=duration
    def play_preview(self):
        print(f"Playing 30 second preview of {self.title} by {self.artist}")
song_a=Song("Ilahi","Arijit Singh",230)
song_b=Song("Heeriye","Jasleen Royal",195)
song_a.play_preview(); song_b.play_preview()

# Tasks 3 and 4: Food order and add_item method.
class FoodOrder:
    def __init__(self,restaurant_name,items,order_total):
        self.restaurant_name=restaurant_name; self.items=items; self.order_total=order_total
    def add_item(self,item,price):
        self.items.append(item); self.order_total+=price
my_order=FoodOrder("Green Leaf Cafe",["Veg Sandwich","Lime Soda"],180)
my_order.add_item("Paneer Wrap",140)
my_order.add_item("Brownie",90)
print(my_order.restaurant_name,my_order.items,my_order.order_total)
