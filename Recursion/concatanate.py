def makelist(elements):
    addition = input("Enter an element to add to the list (or 'x' to finish): ")
    if addition.lower() == 'x':
        return elements
    elements.append(addition)
    return makelist(elements)

e = []

r = makelist(e)
print(r)