#Bit probe, Checking J-th bit

n = int(input("Enter a number: "))
print("Binary: ",bin(n)[2:])
guess = int(input("What is bit 2 of "+str(n)+" ? (0 or 1): "))
input("Bit probe:(n >> 2) & 1 gives the bit its value.Press enter...")
print(n,"Bit 2 =",(n >> 2) & 1," Your Guess:",guess)

correct = (n >> 2) & 1

if correct == guess:
    print("\nThe answers match! You guessed correctly!")
else:
    print("\nUh oh.That's wrong.")