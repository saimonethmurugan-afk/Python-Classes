#Program that uses recursion to see if a user inputted number is a power of 4

n = int(input("Enter a number: "))

def checkpower(n):
    if n<=0:
        return False
    if n==1:
        return True
    if n%4==0:
        return False


if checkpower((n)):
    print("Power of 4")
else:
    print("Not power of 4")