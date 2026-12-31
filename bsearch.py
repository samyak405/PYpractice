def binary(arr, key):

    low =0
    high =len(arr)-1

    while low<= high:
        mid =(low+ high)//2

        if arr[mid]==key:
            print("element found:",mid)
            return mid
        elif key<arr[mid]:
            high = mid-1
        else :
            low = mid+1
    print("element Notfound")
    return -1
arr = [10,20,45,62,4,6,4,88,4,84646,6,46,4,26,66,46,4]
binary(arr,26)

def binary_(arr,key):
    low=0
    high = len(arr)-1
    while low<=high:
        mid= (low+high)//2

        if arr[mid]==key:
            print("element found",mid)
            return mid
        elif key<arr[mid]:
            high = mid -1 
        else :
            low = mid+1
    print("Notfound")
    return -1

arr = [10,20,45,62,4,6,4,88,4,84646,6,46,4,26,66,46,4]
binary_(arr,26)