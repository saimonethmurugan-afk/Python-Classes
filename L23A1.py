#Swapping without third variable using XOR

n = int(input("Enter a number: "))
guess = input("After XOR swap of"+str(n)+" and 8 wha t does n(ur number) become? : ")
a,b = n,8
a ^= b ; b ^= a; a ^= b
input("XOR swaps exchanges the values.Press enter .....")
print("n became: ",a," Your guess: ",guess)