# ============================
#        O(1) FUNCTIONS
# ============================

def c1(n):
    return 123

def c2(n):
    x = n * 2
    return x

def c3(n):
    for _ in range(10):
        pass

def c4(n):
    arr = [1, 2, 3, 4]
    return arr[2]

def c5(n):
    if n > 10:
        return 1
    return 2

def c6(n):
    # Looks like O(n), but loop is constant
    for i in range(1000):
        pass


# ============================
#        O(log n) FUNCTIONS
# ============================

def log1(n):
    while n > 1:
        n //= 2

def log2(n):
    i = 1
    while i < n:
        i *= 2

def log3(n):
    count = 0
    while n > 0:
        n >>= 1
        count += 1

def log4(n):
    # Binary search simulation
    low, high = 0, n
    while low < high:
        mid = (low + high) // 2
        if mid * mid > n:
            high = mid
        else:
            low = mid + 1

def log5(n):
    # Recursive log
    if n <= 1:
        return 1
    return log5(n // 2)


# ============================
#        O(n) FUNCTIONS
# ============================

def lin1(n):
    for i in range(n):
        pass

def lin2(n):
    total = 0
    for i in range(n):
        total += i

def lin3(n):
    arr = []
    for i in range(n):
        arr.append(i)

def lin4(n):
    # Two linear loops → still O(n)
    for i in range(n):
        pass
    for j in range(n):
        pass

def lin5(n):
    # Linear recursion
    if n == 0:
        return 0
    return lin5(n - 1)

def lin6(n):
    # Looks like O(n log n) but log loop is constant
    for i in range(n):
        x = 1
        while x < 100:
            x *= 2


# ============================
#      O(n log n) FUNCTIONS
# ============================

def nlog1(n):
    i = 1
    while i < n:
        for _ in range(n):
            pass
        i *= 2

def nlog2(n):
    for i in range(n):
        x = n
        while x > 1:
            x //= 2

def nlog3(n):
    if n <= 1:
        return 1
    x = 0
    for _ in range(20):  # constant loop
        x += 1
    return nlog3(n // 2)


def nlog4(n):
    # Sorting simulation
    arr = list(range(n, 0, -1))
    arr.sort()

def nlog5(n):
    # Nested: log inside linear
    for i in range(n):
        x = 1
        while x < n:
            x *= 2


# ============================
#        O(n^2) FUNCTIONS
# ============================

def quad1(n):
    for i in range(n):
        for j in range(n):
            pass

def quad2(n):
    total = 0
    for i in range(n):
        for j in range(i):
            total += j

def quad3(n):
    # Quadratic but with branching
    for i in range(n):
        for j in range(n):
            if (i + j) % 2 == 0:
                pass

def quad4(n):
    # Quadratic recursion
    if n <= 1:
        return 1
    return quad4(n - 1) + quad4(n - 1)

def quad5(n):
    # Looks like O(n) but inner loop grows
    for i in range(n):
        for j in range(i * 2):
            pass

functions = {
    "O(1)": [c1, c2, c3, c4, c5, c6],
    "O(log n)": [log1, log2, log3, log4, log5, nlog3],
    "O(n)": [lin1, lin2, lin3, lin4, lin5, lin6, nlog4],
    "O(n log n)": [nlog1, nlog2, nlog4, nlog5],
    "O(n^2)": [quad1, quad2, quad3, quad4, quad5],
}