class Player:
    def __init__(self, name):
        self.name = name

class Team:
    def __init__(self):
        self.players = []

    def add_player(self, player):
        self.players.append(player)

    def display(self):
        print("Team Members:")
        for player in self.players:
            print(player.name)

# Creating Player objects
p1 = Player("Sonal")
p2 = Player("Rushi")
p3 = Player("Shubham")

# Creating Team object
t1 = Team()

# Adding players
t1.add_player(p1)
t1.add_player(p2)
t1.add_player(p3)

# Display team members
t1.display()