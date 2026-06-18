import random
def insertion_sort(data):
    for i in range(1, len(data)):
        item = data[i]
        position = i
        while position > 0 and data[position - 1] > item:
            data[position] = data[position - 1]
            position -= 1
        data[position] = item
    return data

#using for loops
def insertion_sortt(data):
    for marker in range(len(data)-1):#forward loop to mark the position of the element to be compared
        for i in range(marker+1,0,-1):#backward loop to compare the marked element with the previous elements
            if data[i] < data[i-1]: #if the marked element is smaller than the previous element, swap them
                data[i], data[i-1] = data[i-1], data[i]#swap the elements
            else: 
                break #if the marked element is not smaller than the previous element, break the loop
    return data     
listt = []
for i in range(5000):
    listt.append(random.randint(1, 1000))

y = insertion_sortt(listt)
print("h")