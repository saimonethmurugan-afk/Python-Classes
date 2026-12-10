#Printing numbers from 1 to 10 using recursion

#Recursive function
def print1to10(n):
    if(n>10):                #Base case 
        return
    print(n)

    #Recursive calling and adding 1 to n to print all 10 numbers
    print1to10(n+1)

print1to10(1)