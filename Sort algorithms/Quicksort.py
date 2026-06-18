def quicksort(data, start, end):
    if start <= end:
        pivot = data[start]
        left = start + 1
        right = end
        done = False
        while not done:
            while left <= right and data[left] <= pivot:
                left += 1
            while right >= left and data[right] >= pivot:
                right -= 1
            if left < right:
                temp = data[left]
                data[left] = data[right]
                data[right] = temp
            else:
                done = True
        temp = data[start]
        data[start] = data[right]
        data[right] = temp
        quicksort(data, start, right - 1)
        quicksort(data, right + 1, end)
    return data

data = [5, 2, 7, 4, 9, 10, 1, 8, 3]
quicksort(data, 0, len(data) - 1)
print(data)  # Output: [1, 2, 3, 4, 5, 7, 8, 9, 10]

def partition(data, low, high):
    pivot = data[high] # Choosing the last element as the pivot
    marker = low-1 # Pointer for the smaller element

    for i in range(low, high):
        if data[i] <= pivot: # If the current element is smaller than or equal to the pivot
            marker += 1 # Increment the marker
            data[marker], data[i] = data[i], data[marker] # Swap

    pivot = marker + 1 # Place the pivot in the correct position
    data[pivot], data[high] = data[high], data[pivot] # Swap the pivot with the element at the marker

    return pivot



def quicksort_inclass(data, low, high):
    if low >= high:
        return data
    pivot = partition(data, low, high) # Partition the array and get the pivot index
    quicksort_inclass(data, low, pivot-1) # Recursively sort the left subarray
    quicksort_inclass(data, pivot+1, high) # Recursively sort the right subarray

y = partition(data, 0, len(data) - 1)
print(y)  # Output: 4 (the index of the pivot after partitioning)