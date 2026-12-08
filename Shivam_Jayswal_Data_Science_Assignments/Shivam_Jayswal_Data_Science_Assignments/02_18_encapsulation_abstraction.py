# 1. Private play count with getter and setter.
class Song:
    def __init__(self,title): self.title=title; self.__play_count=0
    def set_play_count(self,count):
        if count>=0: self.__play_count=count
    def get_play_count(self): return self.__play_count
track=Song("Safarnama"); track.set_play_count(12); print(track.get_play_count())

# 2. Private movie ticket price.
class MovieTicket:
    def __init__(self,price): self.__price=price
    def get_price(self): return self.__price
    def set_price(self,value):
        if value>0: self.__price=value
ticket=MovieTicket(250); ticket.set_price(300); print(ticket.get_price())

# 3. Private product price and discount.
class MyntraProduct:
    def __init__(self,price): self.__price=price; self.__discount=0
    def set_price(self,value):
        if value>0: self.__price=value
    def get_price(self): return self.__price
    def apply_discount(self,value):
        if 0<=value<=100: self.__discount=value
    def get_final_price(self): return self.__price*(1-self.__discount/100)
shirt=MyntraProduct(1000); shirt.apply_discount(20); print(shirt.get_final_price())

# 4. Private Instagram story viewer count.
class InstaStory:
    def __init__(self): self.__viewer_count=0
    def add_viewer(self): self.__viewer_count+=1
    def get_viewer_count(self): return self.__viewer_count
story=InstaStory(); story.add_viewer(); story.add_viewer(); print(story.get_viewer_count())
