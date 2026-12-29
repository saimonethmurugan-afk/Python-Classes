#Tower of Hanoi - Every specific move

def hanoi(n,a,b,c):
    if n ==1:
        print("Move disk 1 from rod",a,"to rod",b)
        return
    hanoi(n - 1,a,b,c)
    print("Move disk",n," from rod",a," to rod ",b)
    hanoi(n -1,c,b,a)

n = int(input("Enter a number: "))
hanoi(n,"A","C","B")