
def merge(left, right):
    new = []
    while len(left) > 0 and len(right) > 0:
        if left[0] < right[0]:
            new.append(left[0])
            left.pop(0)
        else:
            new.append(right[0])
            right.pop(0)
    if len(left) == 0 and len(right) > 0:
        new.extend(right)
    elif len(left) > 0 and len(right) == 0:
        new.extend(left)
    return new

def merge_sort(arr):
    if len(arr) == 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

print(merge_sort([1,4,3,2,4,5,6,7,2,2,3,4,5,3,19,9,99,3]))