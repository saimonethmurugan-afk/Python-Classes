#Balancing parentheses

def count_paren(n,l=0,r=0):
    if l == n and r == n:
        return 1
    total = 0
    if l > r:
        total += count_paren(n,l,r + 1)
    if l < n:
        total+=count_paren(n,l+1,r)
    return total

n = int(input("Enter a number of pairs: "))
guess = int(input("What is count_paren("+ str(n) + ")? : "))
input("l>r closes . l<n opens - adds 1 at every valid ending.Press enter...")
print("count_paren(" + str(n) + ") = ",count_paren(n)," Your guess: ",guess)

if guess == count_paren(n):
    print("You got it correct!")
else:
    print("You got it wrong.")
