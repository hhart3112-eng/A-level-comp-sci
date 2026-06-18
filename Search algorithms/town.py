
fo = open("C:\\Users\\harri\\Desktop\\Python\\Search algorithms\\townlist.txt", "r")
townlist = []
for line in fo:
    town = line.strip()
    town = town.lower()
    townlist.append(town)

def town_search(townlist, target):
    for i in range(len(townlist)):
        if townlist[i] == target:
            return True
    return False

x = input("search for: ")
y = town_search(townlist, x.lower())
print(y)    