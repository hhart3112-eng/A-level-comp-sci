x = input("Is the equation linear, quadratic, cubic or quartic? (l/q/c/q2): ").strip().lower()
if x == "l":
    a = int(input("Enter the lower limit: "))
    b = int(input("Enter the upper limit: "))
    m = float(input("Enter the slope/the coefficient of x (m): "))
    c = float(input("Enter the y-intercept/the constant term (c): "))
    func_of_b = m * b / 2 + c * b
    func_of_a = m * a / 2 + c * a
    intergral = func_of_b - func_of_a
    print(f"The definite integral from {a} to {b} is: {intergral}")

elif x == "q":
    a = int(input("Enter the lower limit: "))
    b = int(input("Enter the upper limit: "))
    p = float(input("Enter the coefficient of x^2 (p): "))
    q = float(input("Enter the coefficient of x (q): "))
    r = float(input("Enter the constant term (r): "))
    func_of_b = p * b**3 / 3 + q * b**2 / 2 + r * b
    func_of_a = p * a**3 / 3 + q * a**2 / 2 + r * a
    intergral = func_of_b - func_of_a
    print(f"The definite integral from {a} to {b} is: {intergral}")

elif x == "c":
    a = int(input("Enter the lower limit: "))
    b = int(input("Enter the upper limit: "))
    u = float(input("Enter the coefficient of x^3 (u): "))
    v = float(input("Enter the coefficient of x^2 (v): "))
    w = float(input("Enter the coefficient of x (w): "))
    z = float(input("Enter the constant term (z): "))
    func_of_b = u * b**4 / 4 + v * b**3 / 3 + w * b**2 / 2 + z * b
    func_of_a = u * a**4 / 4 + v * a**3 / 3 + w * a**2 / 2 + z * a
    intergral = func_of_b - func_of_a
    print(f"The definite integral from {a} to {b} is: {intergral}")

elif x == "q2":
    a = int(input("Enter the lower limit: "))
    b = int(input("Enter the upper limit: "))
    A = float(input("Enter the coefficient of x^4 (A): "))
    B = float(input("Enter the coefficient of x^3 (B): "))
    C = float(input("Enter the coefficient of x^2 (C): "))
    D = float(input("Enter the coefficient of x (D): "))
    E = float(input("Enter the constant term (E): "))
    func_of_b = A * b**5 / 5 + B * b**4 / 4 + C * b**3 / 3 + D * b**2 / 2 + E * b
    func_of_a = A * a**5 / 5 + B * a**4 / 4 + C * a**3 / 3 + D * a**2 / 2 + E * a
    intergral = func_of_b - func_of_a
    print(f"The definite integral from {a} to {b} is: {intergral}")