def largest():
    largest = 0
    num = 1
    while num != 0:
        num = int(input("Enter a number (0 to stop): "))
        if num == 0:
            return largest
        if num > largest:
            largest = num

print("The largest number is:", largest())