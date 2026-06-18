import random
names = [
    "Aaron", "Abigail", "Adam", "Aisha", "Alan", "Alexandra", "Alice", "Amir", "Amy", "Andrew",
    "Angela", "Anita", "Anthony", "Antonio", "Aria", "Arthur", "Audrey", "Barbara", "Benjamin", "Bethany",
    "Brandon", "Brianna", "Bruce", "Caleb", "Camila", "Carlos", "Catherine", "Charles", "Charlotte", "Chloe",
    "Chris", "Christina", "Christopher", "Claire", "Daniel", "David", "Deborah", "Diego", "Dominic", "Dylan",
    "Edward", "Elijah", "Elizabeth", "Ella", "Emily", "Emma", "Eric", "Ethan", "Eva", "Evelyn",
    "Faith", "Felix", "Fiona", "Francesca", "Gabriel", "George", "Grace", "Hannah", "Harry", "Henry",
    "Isabella", "Jack", "Jacob", "Jade", "James", "Jasmine", "Jason", "Javier", "Jennifer", "Jessica",
    "John", "Jonathan", "Joseph", "Joshua", "Julia", "Justin", "Karen", "Katherine", "Kevin", "Kimberly",
    "Laura", "Lauren", "Leah", "Liam", "Lily", "Logan", "Lucas", "Luis", "Luke", "Madison",
    "Maria", "Mark", "Martha", "Mary", "Matthew", "Megan", "Michael", "Michelle", "Mohammed", "Natalie"
]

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

class Goalkeeper(Player):  
    def __init__(self):      
        self.name = names[random.randint(0, 100)]
        self.strength = random.randint(1,10)
        self.accuracy = random.randint(1,10)

while True:
    print("Next penalty kick")
    print("----------------------")
    print("\n")
    name1 = input("who will take the penalty: ")

    penalty_taker = Player(name1)
    penalty_taker.showstats()
    print("\n")
    goalkeeper = Goalkeeper()
    goalkeeper.showstats()
    print("\n")
    goalkeeper_save = goalkeeper.ontarget()
    if penalty_taker.ontarget > goalkeeper_save:
        print("Shot is on target")

    else:
        print("Shot has missed the target")

    print("\n")
