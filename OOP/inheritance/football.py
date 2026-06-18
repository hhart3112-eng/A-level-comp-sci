import random
class Player():
    def __init__(self, thisname):

        self.name = thisname
        self.strength = random.randint(1,10)
        self.accuracy = random.randint(1,10)

    def __str__(self):
        # return player name
        return self.name

    def showstats(self):
        # show all the player stats
        print(self.name)
        print("strength is",self.strength)
        print("accuracy is",self.accuracy)

    def ontarget(self):
        # check if the player shoots on target
        
        focus = random.random()
        if focus > 0.5:
            print("focus is good")
        else:
            print(self.name,"needs to focus")
            
        power = self.strength + self.accuracy
        result = power * focus

        return result > 5
    
class Team():
    def __init__(self, name, players):
        self.name = name
        self.players = players
    
    def show_team(self):
        print("Team: " , self.name)
        for player in self.players:
            print(player)
        
    def shoot(self):
        scorer = random.choice(self.players)
        print(scorer, "is taking the shot")
        person = Player(scorer)
        person.showstats()
        
        return person.ontarget() > 5
    
team1 = Team("Red Warriors", ["Alice", "Bob", "Charlie"])
team2 = Team("Blue Knights", ["David", "Eve", "Frank"])

team1.show_team()
team2.show_team()
team1_score = 0
team2_score = 0
while True:
    print("Next penalty kick")
    print("----------------------")
    print("\n")
    
    if team1.shoot():
        print("Goal for", team1.name)
        team1_score = team1_score + 1
    else:
        print("Missed by", team1.name)
    
    print("\n")
    
    if team2.shoot():
        print("Goal for", team2.name)
        team2_score = team2_score + 1
    else:
        print("Missed by", team2.name)
    
    print("\n")
    if team1_score > team2_score:
        print(team1.name, "wins this round!")
        break
    elif team2_score > team1_score:
        print(team2.name, "wins this round!")
        break