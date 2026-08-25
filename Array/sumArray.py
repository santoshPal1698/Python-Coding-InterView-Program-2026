def sum(arr):
    sum = 0
    for item in arr:
        sum =sum + item
    return(sum)
    
#  driver functions is run this code

arr = [12,3,4,1,345,56,767,67,69,45,89,9,96]
n = len(arr)
print("Length of array:",n)
ans = sum(arr)

print('sum of the array is ',ans)

