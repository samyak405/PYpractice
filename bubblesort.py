def bubble(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]

    return arr

arr = [10,4,5,4,8,6,8,5,64,6,4,46]

sorted = bubble(arr)
print("after sorting",sorted)



def bubble_(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr = [10,4,6,44,94,9,]
sorted_ = bubble_(arr)
print(sorted_)