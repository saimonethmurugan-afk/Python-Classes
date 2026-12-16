#Tail Recursion counting from 1 to n

def tailrec(n,num):
    if n > num:
        return
    print(n)
    tailrec(n +1,num)

n = int(input("Enter n to print numbers 1 to n."))

tailrec(1,n)