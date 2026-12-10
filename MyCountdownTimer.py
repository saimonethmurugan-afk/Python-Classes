#Recursive function
def print1to10(n):
    if(n==0):                #Base case 
        return
    print(n)

    #Recursive calling and adding 1 to n to print all 10 numbers
    print1to10(n-1)

print1to10(10)