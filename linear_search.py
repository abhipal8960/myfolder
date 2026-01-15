def linear_search(arr,key):
    for i in range(len(arr)):
        if arr[i]==key:
            return i
    return None        
arr=[]    
n=int(input("Enter the how many number: "))
for i in range(n):
    num=int(input("Enter the number: "))
    arr.append(num)
key=int(input("Enter the search element: "))    
result=linear_search(arr,key)
if result != None:
    print("element is found: ",key)
else:
    print("element is not found: ",key)    