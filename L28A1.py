#Reversing numbers with recursion

def flip_number(num):
    if num // 10 == 0:
        return num
    last = num % 10     #Calculating and storing the last digit
    rest = flip_number(num // 10)
    return last * pow(10,len(str(rest))) + rest

n = int(input("Enter a number: "))
guess = input("What is flip_number(" + str(n) +") ? : ")
input("flip_digit takes the last digit and puts it in the front every step.Press enter...")
print("flip_number(" + str(n) + ") = ", flip_number(n),"     Your guess: ",guess)