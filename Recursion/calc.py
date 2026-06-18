a = int(input("input"))
b = int(input("input"))


def calculate(num1, num2):
    while num1 != num2:
        if num1 < num2:
            num2 -= num1
        else:
            x = num1
            num1 -= num2
            num2 = x-num2
    return num1

y = calculate(a, b)
print(y)