def factorial(num,ans):
    if num == 0:
        return ans
    ans = num * ans
    return factorial(num - 1, ans)

factorial_result = factorial(8, 1)
print(factorial_result)