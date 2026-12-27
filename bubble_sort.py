def bubble(arr):
    n=len(arr)
    for i in range(n-1):
        swapped=False
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swapped=True
        if not swapped:
            break
    return arr
arr=list(map(int,input("Enter Bubble Sort Number:").split()))
arr=bubble(arr)
print("Bubble Sort :",arr)