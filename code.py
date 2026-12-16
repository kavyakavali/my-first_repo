arr=[10,20,30,40,50]
key=int(input("enter element to search:"))
low=0
high=len(arr)-1
while low <=high:
    mid=(low+high)//2
    if arr[mid]==key:
        print("element found at position",mid+1)
        break
    elif key>arr[mid]:
        low=mid+1
    else:
        high=mid-1
else:
    print("element not found")