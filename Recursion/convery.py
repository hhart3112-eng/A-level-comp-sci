def function(a, b):
    
    if b < 0:
        return a
    return function(a + a, b - 1)

g = function(2, 5)
print(g)