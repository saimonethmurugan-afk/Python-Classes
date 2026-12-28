#Using recursion to solve the stair climb problem

def ways(stairs):
    if stairs < 0:
        return 0
    if stairs == 0:
        return 1
    return ways(stairs - 1) + ways(stairs - 2)

n = int(input("Enter the number of steps: "))
guess = int(input("What is ways(" + str(n) + ")? :"))
input("ways(stairs) = ways(stairs - 1) + ways(stairs - 2). Both branches always combine.Press enter...")
print("ways(" + str(n) +") =",ways(n)," Your guess: ",guess)

if guess == n:
    print("Your guess was correct!")
else:
    print("Oh no. You guessed wrong!")