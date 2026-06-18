def linear_search(listt, target):
    for i in range(len(listt)):
        if listt[i] == target:
            return True
    return False




x = input("search for: ")
y = linear_search([1, 2, 3, 4, 5], int(x))
print(y)