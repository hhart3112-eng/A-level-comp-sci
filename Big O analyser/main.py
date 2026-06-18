import time
import math
import numpy as np
import random
from functions_database import functions

def measure_time(func, n, target_time=0.001, max_repeats=10000):
    # Run once
    start = time.perf_counter()
    func(n)
    elapsed = time.perf_counter() - start

    # If it's already slow enough, return it
    if elapsed >= target_time:
        return elapsed

    # If not, calculate how many repeats
    repeats = min(int(target_time / max(elapsed, 1e-9)), max_repeats)

    start = time.perf_counter()
    for _ in range(repeats):
        func(n)
    total = time.perf_counter() - start

    return total / repeats

def guess_complexity(func, sizes):
    times = [measure_time(func, n) for n in sizes]
    
    if len(times) < 2:
        return "O(1)"
    
    # Check if times are very small and relatively constant (likely O(1))
    mean_time = np.mean(times)
    std_time = np.std(times)
    cv = (std_time / mean_time) if mean_time > 0 else float('inf')
    
    # For O(1), check if coefficient of variation is very low AND times don't grow
    max_time = max(times)
    min_time = min(times)
    growth_ratio = max_time / min_time if min_time > 0 else float('inf')
    
    # If data is essentially constant, classify as O(1)
    if cv < 0.3 and growth_ratio < 2.5:
        return "O(1)"
        
    # Models with transformation function and polynomial degree
    models = {
        "O(1)": (lambda n: np.ones_like(n), 0),  # Constant fit
        "O(log n)": (lambda n: np.log(n), 1),    # Linear fit to log(n)
        "O(n)": (lambda n: n, 1),                # Linear fit to n
        "O(n log n)": (lambda n: n * np.log(n), 1),  # Linear fit to n*log(n)
        "O(n^2)": (lambda n: n**2, 1),           # Linear fit to n^2
    }
    # Calculate errors for each model
    errors = {}
    for name, (transform, degree) in models.items():
        x_trans = transform(np.array(sizes, dtype=float))
        if len(x_trans) <= degree:
            errors[name] = float('inf')  # Not enough points
            continue
        coeffs = np.polyfit(x_trans, times, degree)
        predicted = np.polyval(coeffs, x_trans)
        ss_res = np.sum((np.array(times) - predicted)**2)
        ss_tot = np.sum((np.array(times) - np.mean(times))**2)
        if ss_tot == 0:
            # Data is constant
            if name == "O(1)":
                r2 = 1.0  # Perfect fit for O(1)
            else:
                r2 = 0.0  # Other models can't fit constant data perfectly
        else:
            r2 = 1 - ss_res / ss_tot
        errors[name] = 1 - r2  # Lower is better (higher R²)
    
    print(f"Times: {times}")
    print(f"CV: {cv}, Growth ratio: {growth_ratio}, Mean time: {mean_time}")
    print(f"Errors: {errors}")
    
    # ...existing code...

    # Prefer simpler complexity when fits are very close
    best_error = min(errors.values())
    close_threshold = 0.002 if best_error < 0.01 else 0.05  # Threshold for considering fits close
    close_models = [name for name, error in errors.items() if error - best_error < close_threshold]
    
    # Order by complexity preference based on growth ratio
    if growth_ratio > 10000:
        complexity_order = ["O(n log n)", "O(n)", "O(n^2)", "O(log n)", "O(1)"]
    elif growth_ratio > 1000:
        complexity_order = ["O(n)", "O(n log n)", "O(n^2)", "O(log n)", "O(1)"]
    elif growth_ratio > 100:
        complexity_order = ["O(n log n)", "O(n)", "O(n^2)", "O(log n)", "O(1)"]
    else:
        complexity_order = ["O(n)", "O(log n)", "O(1)", "O(n log n)", "O(n^2)"]
    
    for complexity in complexity_order:
        if complexity in close_models:
            return complexity
    
    return min(errors, key=errors.get)

# ...existing code...

def choose_function():
    complexity = random.choice(list(functions.keys()))
    func = random.choice(functions[complexity])
    return func, complexity
    

def choose_sizes(func):
    sizes = [100, 500, 1000, 2000, 5000, 10000, 20000, 50000, 100000, 200000, 500000, 1000000]
    chosen = []

    for n in sizes:
        try:
            start = time.perf_counter()
            func(n)
            elapsed = time.perf_counter() - start

            if elapsed > 1.0:  # Increased threshold to include more sizes
                break

            chosen.append(n)
        except RecursionError:
            # Skip this size if recursion limit exceeded
            break

    return chosen if chosen else [10, 20, 50, 100]


chosen_function, complexity_type = choose_function()
print(f"Chosen function: {chosen_function.__name__}")
#print(f"Expected complexity: {complexity_type}")
chosen_sizes = choose_sizes(chosen_function)
print(f"Chosen sizes: {chosen_sizes}")

estimated_complexity = guess_complexity(chosen_function, sizes=chosen_sizes)
print(f"Estimated complexity: {estimated_complexity}")
print(f"Match: {estimated_complexity == complexity_type}")