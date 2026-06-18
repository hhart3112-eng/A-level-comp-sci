class Fraction():
    def __init__(self, numerator, denominator):
        if denominator == 0:
            raise ValueError("Denominator cannot be zero.")
        self.numerator = numerator
        self.denominator = denominator

    def __str__(self):
        string = f"{self.numerator}/{self.denominator}"
        return string
    
    def simplify(self):
        def find_factors(num):
            factors = []
            for i in range(1, num + 1):
                if num % i == 0:
                    factors.append(i)
            return factors

        num_factors = find_factors(self.numerator)
        den_factors = find_factors(self.denominator)
        common_factors = []

        for i in num_factors:
            if i in den_factors:
                common_factors.append(i)
        if common_factors == []:
            common_factors.append(1)
        max_common = max(common_factors)  
        self.denominator = self.denominator // max_common
        self.numerator = self.numerator // max_common

    def decimal(self):
        return self.numerator / self.denominator
    
    def add(self, other):
        new_denminator = self.denominator * other.denominator
        new_numerator = (self.numerator * other.denominator) + (other.numerator * self.denominator)
        return Fraction(new_numerator, new_denminator)
    
    def subtract(self, other):
        new_denminator = self.denominator * other.denominator
        new_numerator = (self.numerator * other.denominator) - (other.numerator * self.denominator)
        return Fraction(new_numerator, new_denminator)
    
    def multiply(self, other):
        new_numerator = self.numerator * other.numerator
        new_denominator = self.denominator * other.denominator
        return Fraction(new_numerator, new_denominator)
    
    def divide(self, other):
        new_numerator = self.numerator * other.denominator
        new_denominator = self.denominator * other.numerator
        return Fraction(new_numerator, new_denominator)

class Quater(Fraction):
    def __init__(self, numerator):
        self.numerator = numerator
        self.denominator = 4

print("You will enter two fractions.")

numer = int(input("Enter numerator: "))
denom = int(input("Enter denominator: "))
fraction1 = Fraction(numer, denom)

print("Before simplification:", fraction1)
fraction1.simplify()
print("Simplified fraction:", fraction1)
print(f"Decimal value: {fraction1.decimal()}")


numer = int(input("Enter numerator: "))
denom = int(input("Enter denominator: "))
fraction2 = Fraction(numer, denom)

print("Before simplification:", fraction2)
fraction2.simplify()
print("Simplified fraction:", fraction2)
print(f"Decimal value: {fraction2.decimal()}")

ans = input("Do you want to add, multiply, subtract or divide the two fractions? (a/m/s/d): ")
if ans == 'a':
    result_fraction = fraction1.add(fraction2)
    result_fraction.simplify() 
    print(result_fraction)

elif ans == 'm':
    result_fraction = fraction1.multiply(fraction2)
    result_fraction.simplify() 
    print(result_fraction)

elif ans == 'd':
    result_fraction = fraction1.divide(fraction2)
    result_fraction.simplify()  
    print(result_fraction)

elif ans == 's':
    result_fraction = fraction1.subtract(fraction2)
    result_fraction.simplify()
    print(result_fraction)

print("Now creating a quarter fraction.")
numer = int(input("Enter numerator for quarter fraction: "))
quarter_fraction = Quater(numer)
print("Quarter fraction:", quarter_fraction)
quarter_fraction.simplify()
print("Simplified quarter fraction:", quarter_fraction)