def bubble_sort(listt):
    n = len(listt)
    passes = 0
    for i in range(n-1): #outer loop to traverse through all elements
        swapped = False #flag to check if any swapping occurs in the inner loop
        for j in range(0, n-i-1): #inner loop to compare adjacent elements and swap if they are in the wrong order
            if listt[j] > listt[j+1]: #if the current element is greater than the next element, swap them
                listt[j], listt[j+1] = listt[j+1], listt[j] #swap the elements
                swapped = True #set the flag to True if a swap occurs
                passes = passes + 1
            passes = passes + 1
            
        if not swapped:
            return passes, listt
    
# Example usage
numbers = [
    42, 7, 103, 58, 19, 4, 88, 16, 230, 91,
    3, 77, 12, 501, 29, 67, 145, 2, 390, 84,
    73, 11, 260, 39, 95, 6, 178, 54, 321, 25,
    410, 1, 87, 33, 205, 14, 72, 499, 63, 108,
    5, 312, 27, 159, 48, 92, 301, 9, 134, 57,
    213, 68, 120, 34, 289, 17, 403, 81, 56, 247,
    13, 76, 98, 222, 31, 141, 8, 360, 44, 110,
    24, 190, 53, 286, 15, 69, 420, 97, 28, 174,
    62, 135, 200, 49, 380, 23, 118, 75, 264, 10,
    330, 21, 143, 66, 500, 18, 83, 40, 275, 55
]

p, sorted_list = bubble_sort(numbers)
print("Sorted list is:", sorted_list)
print("Number of passes:", p)