

class dino():
    
    def __init__(self, name, given_height, given_appetite):
        self.name = name
        self.height = given_height
        self.appetite = given_appetite
        self.speed = 0

    def __str__(self):
        string = self.name + " is " + self.height + " tall, and has the diet of a " + self.appetite
        return string
    
    def gofaster(self):
        self.speed = self.speed + 1

    def goslower(self):
        self.speed = self.speed - 1
        
dinolist = [["T-Rex", "40 foot", "carnivore"],
            ["Triceratops", "30 foot", "herbivore"],
            ["Velociraptor", "2 foot", "Carnivore"]]

for i in range(len(dinolist)):
    print(dinolist[i][0])

ans = int(input("Choose a dino (1 to 3)"))
ans = ans - 1

chosen_dino = dino(dinolist[ans][0], dinolist[ans][1], dinolist[ans][2])
print(chosen_dino)
while True:

    print("The dino's speed is", chosen_dino.speed)
    pedal = input("Input A for accelerate and B for brake")
    if pedal[0] == "A":
        chosen_dino.gofaster()

    if pedal[0] == "B":
        chosen_dino.goslower()



