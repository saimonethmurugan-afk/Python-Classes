#Tail Recursion

def tail_sum(n,acc=0):
    if n == 0:
        return acc
    return tail_sum(n - 1,acc+n)

n = int(input("Enter a number: "))
guess = input("What is tail_sum("+ str(n)+")? : ")
input("tail_sum adds n to acc at each step.Acc increases as n decreases.Press enter...")
print("tail_sum("+ str(n) + ") =",tail_sum(n)," Your guess: ",guess)