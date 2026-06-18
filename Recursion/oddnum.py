def odd_numbers(mylist):

    number = int(input("number: "))

    if number == 0:
        return mylist

    if number%2==1:
        mylist.append(number)

    return odd_numbers(mylist)

mylist = odd_numbers([])
print(mylist)

def test_odd_numbers():
    mylist = []
    num = int(input("number: "))
    while num != 0:
        if num % 2 == 1:
            mylist.append(num)
        num = int(input("number: "))
    return mylist

mylist = test_odd_numbers()
print(mylist)

