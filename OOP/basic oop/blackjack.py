class Card():
    def __init__(self, givensuit, givenrank):
        self.suit = givensuit
        self.rank = givenrank

    def __str__(self):
        x = (self.rank + " of " + self.suit)
        return x

    def __repr__(self):
        return f'{self.rank} of {self.suit}'

import random
suits = ("Hearts", "Diamonds", "Clubs", "Spades")
ranks = ("Ace", "2", "3","4","5","6","7","8","9", "10","Jack","Queen","King")

#main program
player_deck = []

for i in range(2):
    x = random.randint(0, 3)
    y = random.randint(0, 12)
    player_deck.append(Card(suits[x], ranks[y]))

for i in range(len(player_deck)):
    print(player_deck[i])

def compute_hand_total(cards):
    total = 0
    for card in cards:
        if card.rank in ["Jack", "Queen", "King"]:
            total += 10
        elif card.rank == "Ace":
            total += 1
        else:
            total += int(card.rank)
    return total
    
#main
total = compute_hand_total(player_deck)
print("Your total is: ", total)

while True:

    hit_or_stay = input("Would you like to hit or stay? (h/s): ")

    if hit_or_stay == "h":

        x = random.randint(0, 3)
        y = random.randint(0, 12)
        new_card = Card(suits[x], ranks[y])
        player_deck.append(new_card)
        print("You were dealt: ", new_card)
        total = compute_hand_total(player_deck)
        print(f'Total value of your hand: {total}')

        if total == 21:
            print("Blackjack! You hit 21!")
            break
        elif total >= 21:
            print("Bust! You exceeded 21.")
            break
        if len(player_deck) >= 5:
            print("5 Card Charlie! You win!")
            break
    elif hit_or_stay == "s":
        running = False
        print("You chose to stay with a total of: ", total)

        dealer_total = random.randint(16, 23)
        print("Dealer's total is: ", dealer_total)
        if dealer_total > 21 or total > dealer_total:
            print("You win!")
            break
        elif total < dealer_total:
            print("Dealer wins!")
            break
        else:
            print("It's a tie!")
            break


    else:
        print("Invalid input, please enter 'h' or 's'.")


