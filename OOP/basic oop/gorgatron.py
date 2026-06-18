import random

class Character():
    def __init__(self, name):
        self.name = name
        self.strength = random.randint(1, 10)
        self.skill = random.randint(1, 10)
        self.speed = random.randint(1, 10)
        self.weapons = []

    def set_weapon(self, weapon):
        self.weapons.append(weapon)

    def display_stats(self):
        print(self.name, " Stats:")
        print("Strength:", self.strength * "*")
        print("Skill:", self.skill * "*")
        print("Speed:", self.speed * "*")
        print(self.weapons)

your_name = input("Enter your character's name: ")
player = Character(your_name)
grogatron = Character("Gorgatron")

player.display_stats()
grogatron.display_stats()

weapons_list = ["Sword", "Axe", "Bow", "Dagger", "Mace"]
choice = input("Choose your weapon (Sword, Axe, Bow, Dagger, Mace): ")


