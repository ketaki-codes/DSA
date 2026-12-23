def partition(arr,low,high):
    pivot=arr[low]
    i=0
    j=high
    while(i and arr[i]<=pivot):
        i=i+1
    while(j>pivot):
        j=j-1
            