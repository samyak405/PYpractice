def bubble(arr):
    n = len(arr)

    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr [j+1]:
                arr[j],arr[j+1]= arr[j+1],arr[j]

    
    return arr

arr = [10,4,6,10,8,49,0,6,44,52]

swapped = bubble(arr)

print ("after swappinf",swapped)
