#Negative XOR,differing signs

n = int(input("Enter a number: "))
guess = input("Will " + str(n) + "^ -8 be positive or negative? : ")
input("XOR is negative when signs differ.Press enter..")
print(n," ^ -8 = ",n ^ -8," Your guess: ",guess)