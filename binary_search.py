def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while(low<=high):
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1    
    return None        
arr=[]    
n=int(input("Enter the how many element: "))
for i in range(n):
    num=int(input("Enter the element: "))
    arr.append(num)
arr.sort()    
print("sorted arr: ",arr)
key=int(input("Enter the search element: "))
result=binary_search(arr,key)
if result != None:
    print("element is found: ",key)
else:
    print("element is not found: ",key)    