


def hash_string(s):
    hash_value = 0
    for i in range(len(s)):
        hash_value += (i + 1) * ord(s[i])  
    return hash_value


hash_table = []
for i in range(100):
    hash_table.append(None)

x = input("Enter a string to hash: ")
hash_value = hash_string(x)
y =hash_value % 99

hash_table[y] = x