def newton(num, guess):
    if guess * guess == num:
        return guess
    while guess * guess != num:
        oldguess = guess
        guess = (oldguess + (num / oldguess)) / 2
        if guess == oldguess:
            return guess
        if guess * guess == num:
            return guess

y = newton(125, 32173)
print(y)

