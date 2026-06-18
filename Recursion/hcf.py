def factor(a,b):
    if b < 0:
        r = a % b
        a = b
        b = r
        return factor(a,b)
    return a

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
z = factor(x, y)
print("HCF is:", z)