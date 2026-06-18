def test_find_largest(a):
    x = int(input("enter a number: "))
    if x > a:
        largest = x
    else:
        largest = a

    if x == 0:
        return largest
    return test_find_largest(largest)

g = test_find_largest(0)
print(g)

def longest(word, longestt):
    if len(word) > len(longestt):
        longestt = word
    if word == "":
        return longestt
    return longest(word, longestt)