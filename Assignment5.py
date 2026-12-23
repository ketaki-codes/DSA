
partitions = 0
comparisons = 0

def merge_sort(arr):
    global partitions, comparisons

    if len(arr) > 1:    # check the array if it has more than one element
        mid = len(arr) // 2     #it is use to find mid pos

        partitions += 1 #count the partition

        left = arr[:mid] #divide left and right
        right = arr[mid:]

        merge_sort(left) # sort the left and right using recursion
        merge_sort(right)

        i = j = k = 0

        while i < len(left) and j < len(right): #compare the elements
            comparisons += 1     #count the comparison

            if left[i] < right[j]: # if the left element is small
                arr[k] = left[i]
                i += 1
            else:
                arr[k] = right[j]
                j += 1

            k += 1 #to move next

        while i < len(left):#copy the remaining element to left side
            arr[k] = left[i]
            i += 1
            k += 1

        while j < len(right):#copy the remaining element to right side
            arr[k] = right[j]
            j += 1
            k += 1


arr = [28, 17, 44, 5, 10, 81, 11]

merge_sort(arr)#fun call

print("Merge Sorted Array:", arr)
print("Number of Partitions:", partitions)
print("Number of Comparisons:", comparisons)


swaps = 0
partitions = 0

def quick_sort(arr):
    global swaps, partitions
    if len(arr) <= 1:#if arr has 0 or 1 
        return arr
    pivot = arr[-1] #last element as pivot
    left = []
    right = []

    for i in arr[:-1]:#check the element without the pivot
        # If element 
        if i < pivot:
            left.append(i)#element small than pivot 
        else:
            right.append(i)#element greater than pivot 
    partitions += 1

    return quick_sort(left) + [pivot] + quick_sort(right)#to sort and combine

n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)

arr = quick_sort(arr)#fun call

print("Quick Sorted Array:", arr)
print("No. of Partitions:", partitions)
print("No. of Swaps:", swaps)



def Bubble_Sort(arr):
    n = len(arr)
    # Repeat passes through the array
    for i in range(n):
        for j in range(n-i-1):# compare adjacent element
            if arr[j] > arr[j+1]:#if element is greater than next ele
                arr[j], arr[j+1] = arr[j+1], arr[j]#swap element
    return arr

def Binary_Search(arr, key):
    low = 0 # set starting and ending indexes
    high = len(arr) - 1
    while low <= high:# continue searching 
        mid = (low + high) // 2 # to find midd index
        if arr[mid] == key:#check the element matches
            return mid
        elif arr[mid] < key:    #if key is greater, search right side
            low = mid + 1
        else:
            high = mid - 1  #if key is smaller, search left side
    return -1
n = int(input("Enter number of elements: "))
arr = []
for i in range(n):
    x = int(input("Enter element: "))
    arr.append(x)
arr = Bubble_Sort(arr)#func call
print("Sorted Array:", arr)
key = int(input("Enter element to search: "))
result = Binary_Search(arr, key)#func call
if result != -1:
    print("Element found at position:", result + 1)
else:
    print("Element not found")
