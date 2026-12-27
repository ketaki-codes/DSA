partitions=0
comparision=0

def merge_sort(arr):
    global partitions,comparision
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    partitions+=1
    l_half=arr[:mid]
    r_half=arr[mid:]
    l_half=merge_sort(l_half)
    r_half=merge_sort(r_half)
    return merge(l_half,r_half)

def merge(left,right):
    global comparision
    new=[]
    i,j=0,0
    while i<len(left)and j<len(right):
        comparision+=1
        if left[i]<right[j]:
            new.append(left[i])
            i+=1
        else:
            new.append(right[j])
            j+=1
    new.extend(left[i:])  
    new.extend(right[j:])          
    return new    
arr=list(map(int,input("Enter Number to Merge sort:").split()))
arr=merge_sort(arr)
print("Merge Sort:",arr)
print("Partitions:",partitions)
print("Comparison:",comparision)