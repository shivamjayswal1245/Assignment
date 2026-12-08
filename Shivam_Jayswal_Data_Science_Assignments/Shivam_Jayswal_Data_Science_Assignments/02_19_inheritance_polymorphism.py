# 1. Parent playlist and child Spotify playlist.
class Playlist:
    def play(self): print("Playing playlist")
class SpotifyPlaylist(Playlist):
    def play(self): print("Playing Spotify playlist")
Playlist().play(); SpotifyPlaylist().play()

# 2. Override the discount method.
class Product:
    def getDiscount(self): return 5
class MyntraProduct(Product):
    def getDiscount(self): return 15
print(Product().getDiscount(),"%"); print(MyntraProduct().getDiscount(),"%")

# 3. Display profile details polymorphically.
class BasicProfile:
    def __init__(self,username): self.username=username
    def display(self): print("Username:",self.username)
class InfluencerProfile(BasicProfile):
    def __init__(self,username,followers):
        super().__init__(username); self.followers=followers
    def display(self): print("Username:",self.username,"Followers:",self.followers)
def showProfileDetails(profile): profile.display()
showProfileDetails(BasicProfile("travel_diary"))
showProfileDetails(InfluencerProfile("food_with_riya",25000))

# 4. Different ticket classes return different prices.
class Ticket:
    def getPrice(self): raise NotImplementedError
class MovieTicket(Ticket):
    def getPrice(self): return 220
class ConcertTicket(Ticket):
    def getPrice(self): return 850
for ticket in [MovieTicket(),ConcertTicket(),MovieTicket()]: print(ticket.getPrice())
