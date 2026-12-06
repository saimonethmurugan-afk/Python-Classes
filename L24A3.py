#Bit difference

n = int(input("Enter the first number: "))
a = int(input("Enter the second number: "))

guess = int(input("How many bits differ between" +str(n)+" and "+str(a)+"? : "))
input("XOR marks the differing bits and counts the 1s.Press enter...")
diff = bin(n ^ a).count("1")
print(n,"^",a," = binary:",bin(n^a)[2:],"  Different bits:",diff," Your guess: ",guess)

if diff == guess:
    print("YAY! You guessed correctly!")
else:
    print("Uh oh.Your guess was wrong.")
