#Using recursion to find the largest number in an array

def maxelement(a):
    length = len(a)

    if length == 1:
        return a[0]
    return max(a[0],maxelement(a[1:]))

a= [1,4,5,9,13,3782,12,143,12,12,12,12,12,10000000000000000000000000000000]

print("Largest number in the array: ",maxelement(a))