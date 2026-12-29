#Tower of Hanoi

def hanoi(n):
    if n == 0:
        return 0
    return 2 * hanoi(n - 1) + 1

n = int(input("Enter no. of disks: "))
guess = input("What is hanoi("+ str(n) +") ?: ")
input("hanoi(n) = 2 * hanoi(n - 1) + 1 moves the stack of disks twice and the biggest disk once.Press enter...")
print("hanoi(" + str(n) + ") =",hanoi(n),"   Your Guess:",guess)

if guess == hanoi(n):
    print("You guessed correct!")
else:
    print("You guessed wrong.")