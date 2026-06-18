import random

class Player():
    def __init__(self, ID):
        self.ID = ID
        self.position = 0
        self.money = 2000
    
    def __getposition__(self):
        return self.position
    
    def __setposition__(self, position_increase):
        self.position =+ position_increase

    def __getmoney__(self):
        return self.money

    def __setmoney__(self, money_increase):
        self.money =+ money_increase

player_1 = Player("Harriet")
x = random.randint(1, 12)
player_1.position =+ x
print(player_1.position)

win = False
while True:
    ans = input("Press Enter to roll the dice...")
    x = random.randint(1, 40)
    player_1.position =+ x
    print(player_1.position)
    print(player_1.money)
    if player_1.position >= 40:
        player_1.position = player_1.position - 40
        print("You passed GO! Collect $200")
        player_1.money =+ 2000
        break

    if player_1.position/4 == 0:
        print("You landed on a property!")
        player_1.money =- 100
        break

    if player_1.position/7 == 0:
        print("You landed on Chance!")
        chance_card = random.randint(1,3)
        if chance_card == 1:
            print("Advance to GO! Collect $200")
            player_1.position = 0
            player_1.money =+ 2000
        elif chance_card == 2:
            print("Bank pays you dividend of $50")
            player_1.money =+ 50
        else:
            print("Go back 10 spaces")
            player_1.position =- 3
    
    if player_1.money <= 0:
        print("You are bankrupt!")
        break

    if player_1.money >= 5000:
        print("You win!")
        win = True
        break
if win == True:
    print(f"{player_1.ID} has won the game with ${player_1.money}!")

else:
    print(f"{player_1.ID} has lost the game!")
